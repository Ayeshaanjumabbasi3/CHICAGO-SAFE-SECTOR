"""Snapshot-consistent, read-only aggregate research reports and exports."""
import argparse
from datetime import date, datetime
from io import BytesIO
import json
import math
from pathlib import Path
import uuid
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd
from . import forecast as f, verification as v, anomaly, drift

SCOPE = 'Citywide aggregate reported-incident research; no operational enforcement targeting.'
LIMITATIONS = [
    'Forecasts are uncertain estimates. Historical performance does not guarantee future performance.',
    'Recorded incidents do not represent all crime. Fixed geography, category filters and reporting delays limit coverage.',
    'Future accuracy remains unknown until genuine complete outcomes become available. Replay is separate from live verification.',
    'Intervals use horizon-specific validation residuals; nominal 90% is not guaranteed future coverage or accuracy.',
    'Contextual associations do not establish causation. Weather is unavailable unless source metadata establishes otherwise.',
    'Anomalies are unusual observed counts, not criminal intent or proof of wrongdoing. Real labeled outage evaluation is unavailable.',
    'Drift thresholds are review heuristics, not proof of performance degradation; no automatic model replacement.',
    'Calibration uses one reserved gap week and worsened held-out probability metrics.',
    'Educational simulations do not demonstrate crime prevention. No personal data or operational targeting is included.',
    'Legacy monthly/custom forecasts have weak historical interval coverage; this report concerns the separate direct weekly model.',
]


def clean(value):
    """Strict JSON primitives: missing/nonfinite values become null."""
    if isinstance(value, dict): return {str(k): clean(v) for k,v in value.items()}
    if isinstance(value, (list,tuple,np.ndarray)): return [clean(v) for v in value]
    if isinstance(value, (pd.Timestamp,datetime,date)): return value.isoformat()
    if isinstance(value, np.generic): return clean(value.item())
    if isinstance(value, float) and not math.isfinite(value): return None
    if value is pd.NA or value is pd.NaT: return None
    return value


def optional_json(path):
    try: return json.loads(Path(path).read_text())
    except (OSError,ValueError) as exc: return {'status':'unavailable','reason':str(exc)}


def evaluation_rows(metrics):
    rows=[]
    for h,m in metrics.get('metrics_by_horizon',{}).items():
        last=m['last_value_baseline']['mae'];season=m['seasonal_naive_baseline']['mae']
        rows.append(dict(horizon_weeks=int(h),test_observations=m['n'],target_start=m['target_start'],target_end=m['target_end'],
            mae_incidents=m['mae'],rmse_incidents=m['rmse'],wape_percent=100*m['wape'] if m['wape'] is not None else None,
            interval_coverage_percent=100*m['interval_coverage'],mean_interval_width_incidents=m['mean_interval_width'],
            last_value_baseline_mae=last,seasonal_naive_baseline_mae=season,
            improvement_vs_last_percent=100*(1-m['mae']/last) if last else None,
            improvement_vs_seasonal_percent=100*(1-m['mae']/season) if season else None))
    return rows


def capture(target=None, *, series=None, bundle=None, selected_forecast=None, now=None, ledger_path=None):
    """Capture once; renderers never reread mutable artifacts or query the network."""
    series=f.weekly_series() if series is None else series.copy(deep=True)
    bundle=f.load_bundle() if bundle is None else bundle
    utc,_=f._clock_values(now)
    manifest=series.attrs.get('manifest',{})
    if not manifest.get('snapshot_id'): raise ValueError('Report requires a versioned dataset snapshot.')
    watched=[f.MODEL_PATH,f.MODEL_MANIFEST_PATH,f.METRICS_PATH,anomaly.MODEL,anomaly.META,
             f.REPORT_DIR/'calibration_metrics.json',f.REPORT_DIR/'context_ablation.json',f.DATA_DIR/'sources.json']
    before={str(p.relative_to(f.ROOT)):f._sha(p) for p in watched if p.exists()}
    model_meta=optional_json(f.MODEL_MANIFEST_PATH)
    if model_meta.get('model_version')!=bundle.get('model_version'):
        raise ValueError('Loaded forecast model does not match current model manifest.')
    window=f.forecast_window(series.index.max(),utc,bundle['max_horizon'])
    target=target or window['earliest_supported_date']
    predicted=f.forecast_for_date(target,series=series,bundle=bundle,now=utc)
    if selected_forecast is not None:
        for key in ['estimate','lower','upper','origin','target_week','model_version']:
            if predicted[key]!=selected_forecast[key]:raise ValueError('Selected UI forecast does not match report snapshot/model.')
        predicted=dict(selected_forecast)
    predicted['nominal_interval_level']=.9
    predicted['dataset_snapshot_id']=manifest['snapshot_id']
    metrics=optional_json(f.METRICS_PATH)
    if metrics.get('model_version')!=bundle['model_version']:
        metrics={'status':'unavailable','reason':'Evaluation artifact missing or does not match selected model.'}
    try:
        ledger=v.records(ledger_path,read_only=True)
        summaries={mode:v.summarize(ledger[ledger['mode'].eq(mode)] if not ledger.empty else ledger) for mode in ['live','replay']}
        records=v.latest_records(ledger).to_dict('records')
        verification={'status':'available','summaries':summaries,'records':records,
                      'scope':'All recorded model/snapshot versions; rows preserve their own provenance. Latest eligible outcome revision per forecast.'}
    except Exception as exc:
        # SQLite/Pandas errors must not be mistaken for zero verified observations.
        ledger=pd.DataFrame();verification={'status':'unavailable','reason':str(exc),'records':[]}
    try:
        scores=anomaly.current_scores(series,now=utc)
        meta=optional_json(anomaly.META)
        anomalies={'status':'available','model_version':meta.get('model_version'),
                   'method':'StandardScaler + Isolation Forest150; prior12-week median/MAD; validation review threshold',
                   'threshold':meta.get('threshold'),'start':scores.week_start.min(),'end':scores.week_start.max(),
                   'observations':len(scores),'flagged':int(scores.is_anomaly.sum()),
                   'recent_observations':scores.tail(12).to_dict('records'),
                   'anomalies':scores[scores.is_anomaly].to_dict('records')}
    except (OSError,ValueError,KeyError) as exc:anomalies={'status':'unavailable','reason':str(exc)}
    try:
        health=drift.calculate(series,now=utc,bundle=bundle,ledger_frame=ledger,metrics=metrics)
        if verification['status']=='unavailable':health['performance_status']='unavailable: ledger could not be read'
    except (OSError,ValueError,KeyError) as exc:health={'status':'unavailable','reason':str(exc)}
    context=optional_json(f.REPORT_DIR/'context_ablation.json')
    context['sources']=optional_json(f.DATA_DIR/'sources.json')
    if context.get('production_model_version')!=bundle['model_version']:
        context={'status':'unavailable','reason':'Context comparison does not match selected model version.','sources':context['sources']}
    report={'metadata':{'project':'CityMind / Safe Sector','title':'Weekly analytical research report',
             'report_id':uuid.uuid4().hex,'generated_at_utc':utc.isoformat(),'scope':SCOPE,
             'dataset_snapshot_id':manifest['snapshot_id'],'model_version':bundle['model_version']},
            'dataset':{**manifest,'source_url':'https://data.cityofchicago.org/resource/ijzp-q8t2.csv','dataset_identifier':'ijzp-q8t2',
                       'series_start':series.index.min(),'observed_weeks':len(series),'observed_incidents':float(series.sum()),
                       'freshness':f.freshness_summary(series,manifest,optional_json(f.DATA_DIR/'sync_status.json'),now=utc)},
            'forecast':predicted,'evaluation':{'status':metrics.get('status','available'),'reason':metrics.get('reason'),
                       'model_version':metrics.get('model_version'),'horizons':evaluation_rows(metrics)},
            'verification':verification,'calibration':{'method':'Temperature scaling: softmax(log probabilities / T)',
                **optional_json(f.REPORT_DIR/'calibration_metrics.json')},
            'anomaly':anomalies,'drift':health,'context':context,
            'history':[{'week_start':t,'observed_incidents':float(y)} for t,y in series.tail(52).items()],
            'limitations':LIMITATIONS,'artifacts':before}
    after={str(p.relative_to(f.ROOT)):f._sha(p) for p in watched if p.exists()}
    if before!=after:raise ValueError('Artifacts changed during report capture. Generate again.')
    return clean(report)


def json_bytes(report):
    return json.dumps(clean(report),ensure_ascii=False,allow_nan=False,indent=2).encode('utf-8')


def csv_exports(report):
    """Flattened scalar columns, no raw dictionaries in spreadsheet cells."""
    tables={'forecast':[report['forecast']], 'horizon_evaluation':report['evaluation']['horizons'],
            'forecast_history':report['verification'].get('records',[]),
            'verification_summary':[dict(mode=k,**v) for k,v in report['verification'].get('summaries',{}).items()],
            'anomalies':report['anomaly'].get('recent_observations',[]),
            'drift':report['drift'].get('features',[]),'context':report['context'].get('results',[])}
    output={}
    for name,rows in tables.items():
        # Header even for an empty table, with explicit absence, not invented zeros.
        frame=pd.DataFrame(rows) if rows else pd.DataFrame(columns=['status','reason'])
        frame.insert(0,'report_id',report['metadata']['report_id'])
        frame.insert(1,'report_dataset_snapshot_id',report['metadata']['dataset_snapshot_id'])
        output[name]=frame.to_csv(index=False).encode('utf-8-sig')
    return output


def pdf_bytes(report):
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, KeepTogether
    from reportlab.graphics.shapes import Drawing, Line, PolyLine, Polygon, String, Circle
    fonts=f.ROOT/'assets/report_fonts'
    for name,file in [('CityMind','DejaVuSans.ttf'),('CityMindBold','DejaVuSans-Bold.ttf')]:
        if name not in pdfmetrics.getRegisteredFontNames():pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
    navy=colors.HexColor('#192334');gold=colors.HexColor('#b88730')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='BodyCM',fontName='CityMind',fontSize=8,leading=12,spaceAfter=5,wordWrap='CJK'))
    styles.add(ParagraphStyle(name='HeadCM',fontName='CityMindBold',fontSize=13,leading=17,textColor=navy,spaceBefore=12,spaceAfter=7))
    styles.add(ParagraphStyle(name='CellCM',fontName='CityMind',fontSize=7,leading=10,wordWrap='CJK'))
    def fmt(x):
        if x is None:return 'Unavailable'
        if isinstance(x,float):return f'{x:,.3f}'
        return str(x)
    def para(x,style='BodyCM'):return Paragraph(escape(fmt(x)).replace('\n','<br/>'),styles[style])
    story=[para('CityMind / Safe Sector','HeadCM'),para(report['metadata']['title'])]
    def heading(title):story.append(para(title,'HeadCM'))
    def grid(headers,rows,widths=None):
        if not rows:story.append(para('Unavailable / no records.'));return
        data=[[para(h,'CellCM') for h in headers]]+[[para(v,'CellCM') for v in row] for row in rows]
        width=499
        t=LongTable(data,colWidths=widths or [width/len(headers)]*len(headers),repeatRows=1,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#f1e3c4')),('VALIGN',(0,0),(-1,-1),'TOP'),
           ('LINEBELOW',(0,0),(-1,0),.6,gold),('BOTTOMPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),
           ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f4f6f8')])]))
        story.extend([t,Spacer(1,8)])
    def pairs(data):grid(['Field','Value'],[(k.replace('_',' '),v) for k,v in data.items() if not isinstance(v,(dict,list))],[170,329])
    def records(data,columns):grid([label for key,label in columns],[[r.get(key) for key,label in columns] for r in data])
    heading('A. Report identification');pairs(report['metadata'])
    fc=report['forecast'];fresh=report['dataset']['freshness']
    heading('B. Executive summary')
    story.append(para(f"Observed through {fresh['latest_observed_through']}. Forecast {fc['target_week']} to {fc['target_end']}: {fc['estimate']:,.3f} incidents; interval {fc['lower']:,.3f}–{fc['upper']:,.3f}. Status: {fc['forecast_status']}."))
    story.append(para(f"Data status: {fresh['warning']} Anomaly review: {report['anomaly'].get('status')}; input drift: {report['drift'].get('status')}. Verified live performance requires actual eligible outcomes."))
    heading('C. Dataset information');pairs(report['dataset']);pairs(fresh)
    story.append(para('Included categories: '+', '.join(report['dataset'].get('incident_categories',[]))))
    heading('D. Future forecasting');pairs(fc)
    # Vector chart keeps PDF independent of browser/network and raster tooling.
    hist=report['history']; drawing=Drawing(499,200);left,bottom,width,height=45,32,440,135
    values=[r['observed_incidents'] for r in hist]+[fc['upper']];maximum=max(values)*1.1 or 1
    start=pd.Timestamp(hist[0]['week_start']);end=pd.Timestamp(fc['target_week']);span=max(1,(end-start).days)
    x=lambda t:left+width*(pd.Timestamp(t)-start).days/span
    y=lambda n:bottom+height*n/maximum
    drawing.add(Line(left,bottom,left+width,bottom,strokeColor=navy));drawing.add(Line(left,bottom,left,bottom+height,strokeColor=navy))
    pts=[v for r in hist for v in (x(r['week_start']),y(r['observed_incidents']))]
    drawing.add(PolyLine(pts,strokeColor=navy,strokeWidth=1.2))
    tx=x(fc['target_week']);drawing.add(Line(tx,y(fc['lower']),tx,y(fc['upper']),strokeColor=gold,strokeWidth=6))
    drawing.add(Circle(tx,y(fc['estimate']),3,fillColor=navy,strokeColor=navy))
    for xx,text in [(left,str(start.date())),(left+width-65,fc['target_week'])]:drawing.add(String(xx,15,text,fontName='CityMind',fontSize=7))
    drawing.add(String(left,185,'Observed counts (navy); forecast point + empirical interval (gold)',fontName='CityMind',fontSize=8))
    drawing.add(String(0,bottom,'0',fontName='CityMind',fontSize=7));drawing.add(String(0,bottom+height,f'{maximum:,.0f}',fontName='CityMind',fontSize=7))
    story.append(drawing)
    heading('E. Historical forecasting evaluation');pairs(report['evaluation'])
    evals=report['evaluation']['horizons']
    records(evals,[('horizon_weeks','Horizon'),('test_observations','n'),('mae_incidents','MAE'),('rmse_incidents','RMSE'),('wape_percent','WAPE %'),('interval_coverage_percent','Coverage %'),('mean_interval_width_incidents','Width')])
    records(evals,[('horizon_weeks','Horizon'),('target_start','First target'),('target_end','Last target'),('last_value_baseline_mae','Last MAE'),('seasonal_naive_baseline_mae','Season MAE'),('improvement_vs_last_percent','Last skill %'),('improvement_vs_seasonal_percent','Season skill %')])
    story.append(para('Negative skill means deterioration. Coverage is not model accuracy. Metrics are held-out historical counts; no 100-minus-WAPE accuracy is reported.'))
    heading('F. Forecast verification');pairs(report['verification'])
    for mode,summary in report['verification'].get('summaries',{}).items():
        story.append(para(mode.upper()+' verification (fractions for WAPE/coverage/MAPE)'));pairs(summary)
        if not summary['verified']:story.append(para('No verified outcomes; future forecasts remain pending.'))
    records(report['verification'].get('records',[]),[('mode','Mode'),('target_week','Target'),('point','Issued count'),('actual_count','Actual'),('absolute_error','Absolute error'),('covered','Interval hit1/miss0'),('model_version','Model')])
    heading('G. Classification probability calibration')
    cal=report['calibration'];pairs({k:v for k,v in cal.items() if k not in ['raw','calibrated']})
    grid(['Metric','Raw','Calibrated'],[(k,cal.get('raw',{}).get(k),cal.get('calibrated',{}).get(k)) for k in ['brier','log_loss','ece','accuracy']])
    reliability=[]
    for name in ['raw','calibrated']:
        for r in cal.get(name,{}).get('reliability',[]):reliability.append(dict(method=name,**r))
    records(reliability,[('method','Method'),('bin_lower','Bin from'),('bin_upper','Bin to'),('n','n'),('confidence','Confidence'),('accuracy','Accuracy')])
    rel=Drawing(300,180);rel.add(Line(30,25,180,175,strokeColor=colors.grey))
    for name,color in [('raw',navy),('calibrated',gold)]:
        points=[v for r in reliability if r['method']==name and r['n'] and r['confidence'] is not None for v in (30+150*r['confidence'],25+150*r['accuracy'])]
        if len(points)>2:rel.add(PolyLine(points,strokeColor=color,strokeWidth=1.5))
    rel.add(String(35,8,'Confidence 0–1 (x); observed accuracy 0–1 (y)',fontName='CityMind',fontSize=7));story.append(rel)
    story.append(para('Reliability: raw navy, calibrated gold, ideal grey. Separate from count prediction intervals; calibration need not improve.'))
    heading('H. Observed anomaly review');pairs(report['anomaly'])
    for name in ['recent_observations','anomalies']:
        story.append(para(name.replace('_',' ')))
        records(report['anomaly'].get(name,[]),[('week_start','Observed week'),('count','Count'),('expected','Prior median'),('score','IF score'),('is_anomaly','Flag'),('residual','Residual')])
    heading('I. Drift monitoring');pairs(report['drift'])
    records(report['drift'].get('features',[]),[('horizon','h'),('feature','Feature'),('reference_n','Reference n'),('current_n','Current n'),('psi','PSI'),('ks_statistic','KS'),('review','Review')])
    for performance in report['drift'].get('performance',[]):pairs(performance)
    heading('J. Contextual data and ablation');pairs(report['context'])
    story.append(para('Source metadata'))
    def source_sections(data,prefix=''):
        if isinstance(data,dict):
            pairs({prefix+k:v for k,v in data.items() if not isinstance(v,(list,dict))})
            for k,v in data.items():
                if isinstance(v,dict):source_sections(v,prefix+k+' / ')
        elif isinstance(data,list):
            for item in data:source_sections(item,prefix)
    source_sections(report['context'].get('sources',{}))
    records(report['context'].get('results',[]),[('variant','Variant'),('horizon','h'),('n','n'),('mae','MAE'),('rmse','RMSE'),('wape','WAPE fraction'),('improvement_percent','Improvement %')])
    heading('K. Limitations and responsible use')
    for text in report['limitations']:story.append(para(text))
    heading('L. References and reproducibility')
    story.append(para('Chicago dataset: https://data.cityofchicago.org/resource/ijzp-q8t2.csv. Calendar rules: https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/. Project methodology: docs/CityMind_Implementation_Plan/.'))
    pairs(report['artifacts'])
    def footer(canvas,doc):
        canvas.setFont('CityMind',7);canvas.setFillColor(navy)
        canvas.drawString(48,22,'CityMind | aggregate research | '+report['metadata']['report_id'][:12])
        canvas.drawRightString(A4[0]-48,22,f'Page {doc.page}')
    stream=BytesIO();doc=SimpleDocTemplate(stream,pagesize=A4,rightMargin=48,leftMargin=48,topMargin=42,bottomMargin=42,
                                         title=report['metadata']['title'],author='CityMind / Safe Sector')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    return stream.getvalue()


def render(series,bundle,selected_forecast):
    import streamlit as st
    from . import enabled
    if not enabled('reports'):return
    with st.expander('Reports & Downloads'):
        signature=(series.attrs.get('manifest',{}).get('snapshot_id'),bundle['model_version'],selected_forecast['target_week'])
        st.write(f'Report target: {signature[2]} · snapshot {signature[0]} · model {signature[1]}')
        if st.button('Generate Report',key='upgrade_report_generate'):
            st.session_state.pop('upgrade_report_output',None)
            try:
                with st.spinner('Capturing validated data and building report…'):
                    report=capture(selected_forecast['target_week'],series=series,bundle=bundle,selected_forecast=selected_forecast)
                    pdf=pdf_bytes(report);csvs=csv_exports(report);js=json_bytes(report)
                st.session_state['upgrade_report_output']=(signature,report,pdf,csvs,js)
                st.success('Report generated successfully.')
            except Exception as exc:
                st.error(f'Report unavailable: {exc}')
        saved=st.session_state.get('upgrade_report_output')
        if saved:
            old,report,pdf,csvs,js=saved
            if old!=signature:
                st.info('Target, snapshot or model changed. Generate a new report to enable downloads.');return
            st.caption(f"Captured {report['metadata']['generated_at_utc']} · report {report['metadata']['report_id']}")
            st.write(f"Selected estimate: {report['forecast']['estimate']:,.3f} incidents; bounds {report['forecast']['lower']:,.3f}–{report['forecast']['upper']:,.3f}.")
            filename='CityMind_'+signature[2]+'_'+report['metadata']['report_id'][:8]
            st.download_button('Download PDF',pdf,filename+'.pdf','application/pdf',key='upgrade_report_pdf')
            st.download_button('Download JSON',js,filename+'.json','application/json',key='upgrade_report_json')
            for name,data in csvs.items():st.download_button('Download CSV · '+name.replace('_',' '),data,filename+'_'+name+'.csv','text/csv',key='upgrade_report_csv_'+name)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target',help='Date in a supported target week; default next supported future week')
    parser.add_argument('--output',type=Path,default=f.REPORT_DIR/'weekly_report.pdf')
    args=parser.parse_args()
    try:
        report=capture(args.target);pdf=pdf_bytes(report);csvs=csv_exports(report)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_bytes(pdf);args.output.with_suffix('.json').write_bytes(json_bytes(report))
        for name,data in csvs.items():args.output.with_name(args.output.stem+'_'+name+'.csv').write_bytes(data)
        print(json.dumps({'pdf':str(args.output),'bytes':len(pdf),'report_id':report['metadata']['report_id'],'target':report['forecast']['target_week']}))
    except Exception as exc:parser.exit(1,f'Report generation failed: {exc}\n')


if __name__=='__main__':main()
