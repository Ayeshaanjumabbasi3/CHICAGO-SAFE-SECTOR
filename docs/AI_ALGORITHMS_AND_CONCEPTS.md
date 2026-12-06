# AI algorithms and concepts



Preprocessing and metrics below are distinguished from trained models. Complete ordered model inputs and manifests are in the inventory JSON.

| Algorithm / purpose | Source and inputs | Output / training status | Evaluation and UI / limitations |
| --- | --- | --- | --- |
| LightGBM multiclass relative cell-level classification | src/train.py; features.py; dynamic lag, static and cluster features from model_table | Trained original models/lgbm.joblib; Low/Medium/High probabilities | 42,484 test rows: accuracy65.28%, macroF1 63.11%; original seven pages; relative class ≠ count |
| LightGBM pooled direct regression | src/upgrade/forecast.py; observed origin count,lag1/4/12,rolling4/12,trend,horizon,target sin/cos | Trained v3; aggregate count + validation-residual band | Eight horizon results above; Overview; retrospective availability assumption |
| LightGBM recursive count regression | src/forecast.py; daily/weekly historical lags,rolling,calendar; seasonal mixture | Saved daily/weekly models; recursive future counts | Backtest above; Predict a Cell; weak long-range/aggregate bands |
| KMeans + fitted StandardScaler | src/cluster.py; original static feature list in kmeans.joblib | Trained six clusters; original model preserved | Silhouette0.32385; Overview group profiles, maps; descriptive groups not future labels |
| Temperature scaling | src/upgrade/calibration.py; existing classifier log probabilities | Fitted scalar1.05; separate artifact; original probabilities unchanged | Reserved gap origin → untouchedtest; Model Evaluation + optional planning workspace; one-week limitation |
| Isolation Forest + fitted StandardScaler | src/upgrade/anomaly.py; count,prior median,residual,MAD,change | Trained150trees; observed anomaly scores | Observed alert rates and synthetic stress tests above; Overview; no causal labels |
| PSI / two-sample KS; rolling performance rules | src/upgrade/drift.py; training reference vs recent12weeks, stratifiedhorizon; verified ledger | Statistical diagnostics, not trained ML models | Stable/shifted/constant/empty fixtures; Model Evaluation; exploratory thresholds |
| Contextual LightGBM research variants | src/upgrade/context.py; existing features plus month,season,ISO week,holiday count | Two separate trained experiment artifacts | Ablation above; Overview/Model Evaluation; weather unavailable; not approved |
| TF-IDF + Logistic Regression intent classifier | src/upgrade/assistant.py; grouped language examples;unigrams+bigrams | Trained saved sklearn Pipeline; seven intents,confidence,abstention | Metrics above; How It Works; small authored benchmark and low coverage |
| CSP bounded backtracking with pruning | src/upgrade/resource_sim.py; fictional integer units,budget,min/max,workload,priorities | Computed feasible optimum,comparison,explored/prunednodes,runtime; no ML training | Small exhaustive optimality fixtures; Simulation; hypothetical utility not prevention |
| BFS / Dijkstra graph search | src/city_graph.py; H3 adjacency,existing costs | Paths,hop coverage,response distances; no ML training | Original graph tests; Risk Map/Patrol Allocation/Simulation; classroom costs |
| Greedy coverage + local search | src/patrol.py; original classifier graph,unitbudget,hopradius | Existing simulated selection; no ML training | Original tests and historical replay; unchanged; new forecasts not connected |
| Seeded simulation baselines / historical replay | src/simulate.py; original past graph periods | Comparison coverage/cost statistics | Original tests + Simulation; random baseline explicitly educational, never future forecasts |
| TreeSHAP explanations | src/explain.py / app.py original explanation path; classifier features | Feature contributions from trained tree model | Predict a Cell; explanatory association not causality |
| Original logistic-regression classification baseline | src/train.py; original feature table | Saved validation benchmark; no standalone active saved model | reports/val_metrics.json; Model Evaluation; not a second production model |


Day4 report generation is presentation/integration code, not another ML model. StandardScaler and TF-IDF are fitted transformations; MAE/RMSE/WAPE, PSI/KS and Brier/ECE are metrics/statistics, not independent trained predictors.
