"""Optional planning, comparison and audit tools; uses the saved model and grid."""
import hashlib
import io
import json
import time
from datetime import datetime, timezone

import altair as alt
import h3
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image, ImageDraw, ImageFont

from src.config import ROOT, PROC, MODELS, LEVEL_NAMES
from src.patrol import covered_cells, greedy_allocate, objective, top_k_cells
from src.simulate import predict_week, WEEK

COLORS = ['#51c78e', '#efb946', '#ee7388']
STORE = ROOT / 'reports' / 'planning_history'


@st.cache_data(show_spinner=False)
def fingerprint(path, modified):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


@st.cache_data(show_spinner=False, max_entries=100)
def prediction(_assets, week, revision):
    rows = _assets.table.loc[_assets.table.week_start.eq(week)]
    return predict_week(_assets.model, _assets.features, rows)


def digest(path):
    return fingerprint(str(path), path.stat().st_mtime_ns)


@st.cache_data(show_spinner=False)
def geometry(cells):
    # Vega's spherical projection expects clockwise exterior rings.
    features = []
    for cell in cells:
        ring = [[lng, lat] for lat, lng in reversed(h3.cell_to_boundary(cell))]
        ring.append(ring[0])
        features.append(dict(type="Feature", geometry=dict(type="Polygon", coordinates=[ring]),
                             properties=dict(cell=cell)))
    return features


def manifest(origin, settings):
    return dict(created=datetime.now(timezone.utc).isoformat(), origin=str(origin),
                target=str(origin + WEEK), settings=settings,
                model_sha256=digest(MODELS / 'lgbm.joblib'),
                data_sha256=digest(PROC / 'app_table.parquet'),
                app_sha256=digest(ROOT / 'app.py'))


def temperatures(p, temperature):
    from src.upgrade.calibration import transform
    return transform(p, temperature)


def inspect_patrol(cell):
    st.session_state['planner_patrol_cell'] = cell
    st.session_state['page'] = 'Patrol Allocation'


def calibration(_assets, revision):
    from src.upgrade.calibration import load
    temperature = load()['temperature']
    result = {}
    for split in ['val', 'test']:
        rows = _assets.table.loc[_assets.table.split.eq(split) & _assets.table.next_level.notna()]
        p = _assets.model.predict_proba(rows[_assets.features])
        result[split] = (p, rows.next_level.astype(int).to_numpy(), rows)
    return temperature, result


@st.cache_data(show_spinner=False, max_entries=2)
def training_reference(path, features, revision):
    """The compact app table omits train rows. Load only training features."""
    train = pd.read_parquet(path, columns=list(features), filters=[("split", "==", "train")])
    if train.empty:
        raise ValueError("The training reference is empty.")
    return train.mean(), train.std().replace(0, np.nan)


def map_export(frame, heading, settings, mode='Risk'):
    image = Image.new('RGB', (1400, 1400), '#101624')
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(str(ROOT / 'assets/report_fonts/DejaVuSans.ttf'), 23)
    draw.text((35, 25), heading, fill='#fff5dd', font=font)
    draw.text((35, 65), settings[:115], fill='#b8c5d8', font=font)
    bounds = [h3.cell_to_boundary(c) for c in frame.index]
    pts = np.array([point for polygon in bounds for point in polygon])
    lat0, lng0 = pts.min(axis=0); lat1, lng1 = pts.max(axis=0)
    scale = min(1220 / ((lng1-lng0)*.75), 1050 / (lat1-lat0))
    for (_, row), polygon in zip(frame.iterrows(), bounds):
        xy = [(700+(lng-(lng0+lng1)/2)*.75*scale, 710-(lat-(lat0+lat1)/2)*scale) for lat,lng in polygon]
        draw.polygon(xy, fill=row['color'], outline='#101624')
    legend={'Risk':'Green: Low | Amber: Medium | Rose: High',
            'Change':'Rose: Up | Blue: Down | Gray: Same',
            'Uncertainty':'Gold: uncertain | Gray: above threshold',
            'Coverage gaps':'Rose: High and uncovered | Gray: other cells'}[mode]
    draw.text((35, 1280), legend+' | FORECAST', fill='#ffdb91', font=font)
    draw.text((35, 1325), 'Chicago H3 grid | Source: Chicago incident exports | OpenStreetMap contributors', fill='#b8c5d8', font=font)
    buffer = io.BytesIO(); image.save(buffer, format='PNG')
    return image, buffer.getvalue()


def render(cg, assets, origin):
    with st.expander('Planning workspace · compare, export and review', expanded=False):
        tabs = st.tabs(['Compare & inspect', 'Patrol scenarios', 'Model confidence', 'History & release checks'])
        revision = digest(MODELS / 'lgbm.joblib')
        weeks = sorted(assets.table.week_start.unique())
        with tabs[0]:
            restored = st.session_state.pop('planner_restore', None)
            if restored:
                for name, value in restored.items():
                    st.session_state['planner_'+name] = value
            if 'planner_baseline' not in st.session_state:
                shared = st.query_params.get('baseline')
                st.session_state.planner_baseline = next((w for w in weeks if str(pd.Timestamp(w).date()) == shared), weeks[max(0, weeks.index(origin)-1)])
            if 'planner_threshold' not in st.session_state:
                try: st.session_state.planner_threshold = min(.95,max(.35,float(st.query_params.get('threshold',.6))))
                except ValueError: st.session_state.planner_threshold = .6
            modes = ['Risk', 'Change', 'Uncertainty', 'Coverage gaps']
            if 'planner_mode' not in st.session_state:
                st.session_state.planner_mode = st.query_params.get('mode','Risk') if st.query_params.get('mode','Risk') in modes else 'Risk'
            a,b,c = st.columns(3)
            baseline = a.selectbox('Baseline origin week', weeks, key='planner_baseline')
            threshold = b.slider('Uncertain if top probability below', .35, .95, step=.05, key='planner_threshold')
            mode = c.selectbox('Comparison map mode', modes, key='planner_mode')
            started = time.perf_counter()
            try:
                with st.spinner('Preparing comparison…'):
                    current = prediction(assets, origin, revision)
                    prior = prediction(assets, baseline, revision).reindex(current.index)
            except (ValueError, OSError) as error:
                st.error(f'Cannot prepare this forecast: {error}')
                if st.button('Retry comparison'): prediction.clear(); st.rerun()
                return
            frame = current.copy()
            p = current.to_numpy(); old = prior.to_numpy().argmax(axis=1); new = p.argmax(axis=1)
            frame['level'] = new; frame['prior_level'] = old
            frame['confidence'] = p.max(axis=1); frame['margin'] = np.sort(p, axis=1)[:,-1]-np.sort(p, axis=1)[:,-2]
            frame['uncertain'] = frame.confidence.lt(threshold)
            frame['change'] = np.where(new>old,'Up',np.where(new<old,'Down','Same'))
            area_lookup = assets.static.set_index('cell').community_area
            frame['community'] = [assets.metadata['areas'].get(str(int(area_lookup[c])),str(area_lookup[c])) for c in frame.index]
            radius = cg.G.graph.get('patrol_radius',1)
            covered = covered_cells(cg,cg.patrol_cells(),radius) if cg.patrol_cells() else set()
            frame['covered'] = frame.index.isin(covered)
            frame['color'] = [COLORS[x] for x in new]
            if mode=='Change': frame['color'] = frame.change.map({'Up':'#ee7388','Down':'#82a6dc','Same':'#41506a'})
            if mode=='Uncertainty': frame['color'] = np.where(frame.uncertain,'#ffdb91','#41506a')
            if mode=='Coverage gaps': frame['color'] = np.where((new==2)&~frame.covered,'#ee7388','#41506a')
            st.write(f'Target {origin+WEEK:%d %b %Y} versus {baseline+WEEK:%d %b %Y} · {len(frame)} cells · {mode} · {frame.uncertain.sum()} uncertain')
            st.caption(f'Data observation window ends {assets.table.week_start.max() + pd.Timedelta(days=6):%d %b %Y}. Model file updated {datetime.fromtimestamp((MODELS/"lgbm.joblib").stat().st_mtime,timezone.utc):%d %b %Y %H:%M UTC}. Forecast generated from the selected origin.')
            coords = geometry(tuple(frame.index))
            for feature,(cell,row) in zip(coords,frame.iterrows()):
                feature['properties'].update(community=row.community,color=row.color,confidence=row.confidence,change=row.change)
            chart=alt.Chart(alt.Data(values=coords)).mark_geoshape(stroke='#101624',strokeWidth=.6).encode(color=alt.Color('properties.color:N',scale=None,legend=None),tooltip=['properties.cell:N','properties.community:N','properties.change:N',alt.Tooltip('properties.confidence:Q',format='.1%')]).project('mercator').properties(height=480)
            st.altair_chart(chart,theme=None)
            st.caption({'Risk':'Green = Low; amber = Medium; rose = High.','Change':'Rose = moved up; blue = moved down; gray = unchanged.','Uncertainty':'Gold = below the chosen confidence threshold; gray = above.','Coverage gaps':'Rose = High-risk cell outside the current patrol radius.'}[mode])
            counts=pd.crosstab(pd.Series(old,name='Previous'),pd.Series(new,name='Current')).reindex(index=range(3),columns=range(3),fill_value=0)
            counts.index=LEVEL_NAMES;counts.columns=LEVEL_NAMES
            st.dataframe(counts)
            selected = st.selectbox('Find and select a cell (keyboard searchable)',frame.index,format_func=lambda x:f'{x} · {frame.loc[x,"community"]}')
            row=frame.loc[selected]
            st.dataframe(frame[['community','level','prior_level','change','confidence','margin','uncertain','covered']],height=180)
            st.write(f'{row.community} · {LEVEL_NAMES[row.level]} · top confidence {row.confidence:.1%} · margin {row.margin:.1%} · covered: {bool(row.covered)}')
            st.code(selected,language=None)
            st.button('Inspect patrol coverage',key='planner_inspect',on_click=inspect_patrol,args=(selected,))
            st.dataframe(frame.loc[(new==2)&(old!=2)].sort_values('confidence',ascending=False),hide_index=False)
            summary=frame.groupby('community').agg(cells=('level','size'),high=('level',lambda s:int((s==2).sum())),uncertain=('uncertain','sum'),covered=('covered','sum'))
            st.dataframe(summary)
            settings=dict(baseline=str(pd.Timestamp(baseline).date()),threshold=threshold,mode=mode)
            if st.button('Save view preset'):st.session_state['planner_preset']=dict(baseline=baseline,threshold=threshold,mode=mode)
            if st.button('Restore view preset',disabled='planner_preset' not in st.session_state):st.session_state['planner_restore']=st.session_state.planner_preset;st.rerun()
            if st.button('Create share link settings'):
                st.query_params['baseline']=settings['baseline'];st.query_params['threshold']=str(threshold);st.query_params['mode']=mode
                st.query_params['origin']=str(pd.Timestamp(origin).date())
                st.info('Copy the browser address to share the comparison settings.')
            image,png=map_export(frame,f'FORECAST · target {origin+WEEK:%d %b %Y}',f'{mode}; baseline target {baseline+WEEK:%d %b %Y}; uncertain < {threshold:.0%}',mode)
            st.download_button('Export map PNG',png,'forecast-map.png','image/png')
            brief=Image.new('RGB',(1400,1400),'#101624');bd=ImageDraw.Draw(brief)
            bf=ImageFont.truetype(str(ROOT / 'assets/report_fonts/DejaVuSans.ttf'), 23)
            lines=['SAFE SECTOR | Planning brief',f'Origin: {origin:%d %b %Y} | Target: {origin+WEEK:%d %b %Y}',
                   f'Baseline target: {baseline+WEEK:%d %b %Y}',f'Mode: {mode} | Uncertainty threshold: {threshold:.0%}',
                   f'Cells: {len(frame)} | Uncertain: {int(frame.uncertain.sum())}',
                   f'Patrol units: {len(cg.patrol_cells())} | Radius: {radius} hops',
                   'Selected cell: '+selected, 'Top newly High-risk cells:']
            lines += [f'{cell} | {r.community} | {r.confidence:.1%}' for cell,r in frame.loc[(new==2)&(old!=2)].sort_values('confidence',ascending=False).head(8).iterrows()]
            lines += ['Model probabilities require human review.','Sources: bundled Chicago exports; OpenStreetMap contributors.',
                      'Generated UTC: '+datetime.now(timezone.utc).isoformat()]
            for i,line in enumerate(lines):bd.text((45,45+i*47),line,fill='#fff5dd' if i else '#ffdb91',font=bf)
            pdf=io.BytesIO();image.save(pdf,format='PDF',resolution=120,save_all=True,append_images=[brief])
            st.download_button('Export map brief PDF',pdf.getvalue(),'forecast-brief.pdf','application/pdf')
            run=manifest(origin,settings)
            st.download_button('Download reproducible manifest',json.dumps(run,indent=2),'forecast-manifest.json','application/json')
            with st.expander('Sources and limitations'):
                st.write('Chicago incident exports and H3 resolution 8. Recorded incidents reflect reporting and prior police activity. Forecasts support human review. Road data: © OpenStreetMap contributors. Model and data hashes are in the manifest.')
        with tabs[1]:
            st.write('Scenario plans use the current forecast and shared graph.')
            cg_week=cg.G.graph.get('week_start')
            if cg_week != origin:
                cg.set_week(assets.table.loc[assets.table.week_start.eq(origin)]);cg.set_risk(current);cg.set_patrols([])
            selected=st.session_state.get('planner_patrol_cell',selected)
            st.write(f'Inspect cell {selected}: covered = {selected in covered}')
            units=st.slider('Scenario patrol units',1,20,10)
            hops=st.slider('Scenario coverage radius',1,3,1)
            locked=st.multiselect('Locked patrol cells',frame.index)
            excluded=st.multiselect('Excluded patrol cells',frame.index)
            max_moves=st.slider('Maximum relocations from current plan',0,20,20)
            old_plan = cg.patrol_cells()
            inputs = (origin, revision, st.session_state.get("city_revision"), units, hops,
                      tuple(locked), tuple(excluded), max_moves, tuple(sorted(old_plan)))
            if st.session_state.get("planner_scenario", {}).get("inputs") != inputs:
                st.session_state.pop("planner_scenario", None)
            if st.button('Compare constrained scenarios',type='primary'):
                st.session_state.pop("planner_scenario", None)
                if set(locked)&set(excluded) or len(locked)>units:st.error('Locked and excluded cells must differ; locked cells cannot exceed units.')
                else:
                    if old_plan and len(old_plan)!=units:st.error('Use the current unit count when limiting relocations, or clear the current plan first.')
                    else:
                        plan=list(dict.fromkeys(locked))
                        candidates=[x for x in frame.index if x not in excluded and x not in plan]
                        while len(plan)<units and candidates:
                            allowed=[x for x in candidates if not old_plan or len(set(plan+[x])-set(old_plan))<=max_moves]
                            if not allowed:break
                            best=max(allowed,key=lambda x:objective(cg,plan+[x],hops));plan.append(best);candidates.remove(best)
                        if len(plan)!=units:st.error('The optimizer could not find a complete plan with these constraints. Relax a constraint and retry.')
                        else:
                            base=top_k_cells(assets.history,units)
                            random_plan=np.random.default_rng(42).choice(frame.index,size=units,replace=False).tolist()
                            result=pd.DataFrame([dict(strategy=name,expected_risk=objective(cg,p,hops),covered_cells=len(covered_cells(cg,p,hops))) for name,p in [('Constrained model',plan),('Historical hotspots',base),('Random (seed 42)',random_plan)]])
                            st.session_state['planner_scenario'] = dict(cells=plan, radius=hops, inputs=inputs, result=result)
            if 'planner_scenario' in st.session_state:
                st.dataframe(st.session_state['planner_scenario']['result'])
            if st.button('Apply scenario',disabled='planner_scenario' not in st.session_state):
                plan = st.session_state.pop("planner_scenario")
                cg.set_patrols(plan["cells"], radius=plan["radius"])
                st.session_state["planner_applied"] = True
                st.rerun()
            if st.session_state.pop("planner_applied", False):
                st.success("Scenario applied to the shared deployment map.")
        with tabs[2]:
            if st.button('Evaluate calibration and uncertainty'):
                with st.spinner('Evaluating validation and held-out test predictions…'):
                    temperature,results=calibration(assets,revision)
                metrics=[]
                for split,(raw,y,rows) in results.items():
                    for name,prob in [('Original',raw),('Temperature calibrated',temperatures(raw,temperature))]:
                        metrics.append(dict(split=split,method=name,log_loss=float(-np.log(np.clip(prob[np.arange(len(y)),y],1e-9,1)).mean()),brier=float(((prob-np.eye(3)[y])**2).sum(axis=1).mean())))
                st.write(f'Temperature {temperature:.2f} loaded from the reserved-gap calibration artifact. The live forecasts retain the original probabilities. See Model Evaluation for sample size and limitations.')
                st.dataframe(pd.DataFrame(metrics))
                raw,y,rows=results['test'];confidence=raw.max(axis=1)
                audit=pd.DataFrame(dict(confidence=confidence,correct=raw.argmax(axis=1)==y,week=rows.week_start.to_numpy(),cluster=rows.cluster.to_numpy(),risk=np.array(LEVEL_NAMES)[raw.argmax(axis=1)]))
                audit['bin']=pd.cut(confidence,[0,.4,.5,.6,.7,.8,.9,1],include_lowest=True)
                reliability=audit.groupby('bin',observed=True).agg(confidence=('confidence','mean'),accuracy=('correct','mean'),samples=('correct','size')).reset_index();reliability['bin']=reliability.bin.astype(str)
                st.dataframe(reliability)
                for group in ['week','cluster','risk']:st.dataframe(audit.groupby(group).agg(samples=('correct','size'),accuracy=('correct','mean'),confidence=('confidence','mean')))
            source = PROC / "model_table.parquet"
            try:
                mean, std = training_reference(source, tuple(assets.features), source.stat().st_mtime_ns)
            except (OSError, ValueError, KeyError) as exc:
                st.info(f"Training reference unavailable: {exc}")
            else:
                latest=assets.table.loc[assets.table.week_start.eq(origin),assets.features]
                drift=((latest.mean()-mean).abs()/std).rename('mean_shift_in_training_std').sort_values(ascending=False)
                st.dataframe(drift.dropna().head(12));st.caption('A mean shift above 1 training standard deviation deserves review; this is a diagnostic, not a retraining rule.')
        with tabs[3]:
            rationale=st.text_area('Planner rationale for this forecast or plan')
            if st.button('Save forecast and decision record'):
                STORE.mkdir(parents=True,exist_ok=True)
                stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
                record=manifest(origin,settings);record.update(rationale=rationale,patrols=cg.patrol_cells(),radius=cg.G.graph.get('patrol_radius'))
                (STORE/f'{stamp}.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
                frame.to_csv(STORE/f'{stamp}.csv');st.success('Saved a new forecast snapshot and decision record.')
            records=sorted(STORE.glob('*.json'),reverse=True) if STORE.exists() else []
            if records:
                chosen=st.selectbox('Saved release',records,format_func=lambda p:p.stem)
                saved=json.loads(chosen.read_text(encoding='utf-8'));st.json(saved)
                st.download_button('Download saved forecast',chosen.with_suffix('.csv').read_bytes(),chosen.stem+'.csv','text/csv')
                snapshot=pd.read_csv(chosen.with_suffix('.csv'),index_col=0)
                outcomes=assets.table.loc[assets.table.week_start.eq(pd.Timestamp(saved['origin'])),['cell','next_level','next_count']].set_index('cell')
                st.dataframe(snapshot.join(outcomes))
            if st.button('Run deployment checks'):
                checks=dict(grid_unique=assets.static.cell.is_unique,model_features=list(assets.model.feature_name_)==assets.features,probabilities_finite=bool(np.isfinite(p).all()),probabilities_sum=bool(np.allclose(p.sum(axis=1),1)),grid_matches=set(current.index)==set(assets.static.cell),all_weeks_present=bool(len(weeks)>1),export_generated=png.startswith(b'\x89PNG'))
                st.dataframe(pd.DataFrame(checks.items(),columns=['Check','Passed']))
                if all(checks.values()):st.success('Release data and export checks passed.')
                else:st.error('Resolve failed checks before releasing this forecast.')
