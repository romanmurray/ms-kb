---
type: product
suite: Azure
category: ai
pillars: [Azure]
deployment-model: [cloud]
aliases: [Azure ML, AzML, AML, Azure Machine Learning service]
part-of:
  - "[[Microsoft Azure]]"
related:
  - "[[Microsoft Azure]]"
  - "[[Microsoft Foundry]]"
  - "[[Azure OpenAI Service]]"
  - "[[Azure Synapse Analytics]]"
  - "[[Microsoft Fabric]]"
  - "[[Azure Arc]]"
  - "[[Azure Monitor]]"
  - "[[Microsoft Purview]]"
tags: [product, azure, ai, ml, mlops, platform]
url: https://learn.microsoft.com/en-us/azure/machine-learning/
---

# Azure Machine Learning

> **Microsoft's end-to-end MLOps platform — train, deploy, and manage ML models with full lifecycle controls.** Where [[Microsoft Foundry]] is the gen-AI **app-and-agent factory** (prompting, grounding, evaluation, agents), Azure ML is the **ML lifecycle platform** — training, pipelines, registry, AutoML, Designer, MLOps. Microsoft positions Azure ML as a component of the broader Microsoft Foundry umbrella, but it retains its own portal at **ml.azure.com** (vs Foundry's **ai.azure.com**), its own SDK, and its own docs tree at `/azure/machine-learning/`. Neither is deprecated; pick by workload shape.

## What it is

Azure ML is a managed service for the **full ML project lifecycle**: data ingestion and labeling, experimentation, distributed training, hyperparameter tuning, model registry, deployment to real-time or batch endpoints, monitoring, retraining, and audit. It's framework-agnostic (PyTorch, TensorFlow, scikit-learn, XGBoost, LightGBM, plus R and .NET) and strongly MLOps-shaped — Git + MLflow + CI/CD integrations are native, not bolted on. Customers land on Azure ML when they're bringing their own models, their own data-science workflows, and need production-grade governance around the lifecycle.

### Core components

- **Azure ML studio** (`ml.azure.com`) — web UI for authoring, runs, experiments, endpoints, model registry; distinct from Foundry's `ai.azure.com`
- **Designer** — drag-and-drop visual ML pipeline builder (no-code); distinctively Azure ML, no Foundry equivalent
- **AutoML** — automated algorithm selection, featurization, hyperparameter tuning; available via UI or Python SDK
- **Notebooks** — managed Jupyter, integrates with VS Code (web or desktop)
- **Foundry Models catalog access** — Azure ML surfaces the shared **Microsoft Foundry Models** catalog (Microsoft's doc title is literally *"Explore Microsoft Foundry Models in Azure Machine Learning"*). The catalog itself is a Foundry-layer asset, not Azure-ML-native — customers reach the same models from either portal
- **Compute** — compute clusters, serverless compute, Azure ML Kubernetes, attached Synapse Spark pools; GPU options for distributed training
- **Managed endpoints** — real-time (online, HTTPS) and batch scoring; abstracts infra
- **Data labeling** — managed image/text labeling projects with coordination for labeler teams
- **Responsible AI toolkit** — fairness, explainability, tracking, auditability

### Prompt flow — winding down

Azure ML's **prompt flow** tool was a shared gen-AI-app development surface (also exposed via Foundry). Microsoft has announced feature-development ended **2026-04-20**, with full retirement targeted **2027-04-20**. The recommended migration path is **[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/)**, which sits under the Foundry umbrella. Customers currently using prompt flow should plan migration inside the one-year runway; new gen-AI projects should start in Foundry / Agent Framework directly. Mentioning this only to set expectations — prompt flow is not a reason to pick Azure ML in 2026.

### MLOps capabilities

- **Git integration** — code snapshots per job
- **MLflow integration** — native, not a plugin
- **ML pipelines** — DAG-based, scheduled or event-triggered
- **Azure Event Grid integration** — custom triggers on model/job events
- **CI/CD** — first-class GitHub Actions and Azure DevOps integration
- **Audit trails** — lineage between jobs, assets, containers, data, compute; code snapshots + logs per run
- **Apache Airflow support** — `airflow-provider-azure-machinelearning` package for customers standardizing on Airflow

### Enterprise security integrations

- Azure Virtual Networks + network security groups (training + inference in-VNet)
- Azure Key Vault for secrets (including storage credentials)
- Azure Container Registry (behind VNet)
- [[Microsoft Purview]] data-catalog registration — Azure ML workspaces can be scanned and registered in Purview
- Data residency — Microsoft states Azure ML does not store or process data outside the deployment region

## Pricing model

**Consumption-based. No service-tier fee for Azure ML itself — you pay for the underlying resources.**

- **Compute** — per-second billing on the VM or serverless compute size chosen; CPU, GPU, or low-priority SKUs
- **Azure ML managed-compute surcharge (load-bearing for deal sizing)** — Microsoft's "no Azure ML service fee" framing is officially accurate but misleading at quoting time. Azure ML **managed compute clusters** carry roughly a **25% markup over raw Azure VM on-demand pricing** for the same SKU. Worked example: NC96ads A100 v4 is ~**$39.91/hr** under Azure ML managed compute vs ~**$31.93/hr** as a raw Azure VM. Reservations and Savings Plans discount the **VM layer** only; they **do not** cover the Azure ML surcharge. Verify current rates at quote time — this is where partners most commonly mis-size Azure ML deals.
- **Commitment options** — Azure Reservations (1-year, 3-year) and [[Azure Savings Plan for Compute]] apply to the VM-compute layer under Azure ML compute clusters; meaningful discount on predictable training/inference volume, but see the surcharge note above
- **Managed endpoints** — priced on the underlying compute while the endpoint is live (for online endpoints) or running (for batch); managed-compute surcharge applies
- **Storage + egress** — standard Azure Storage rates for datasets, model artifacts, logs
- **Foundry Models access from Azure ML** — pricing flows through the underlying provider (Azure OpenAI per-token, Mistral/Meta/Cohere/NVIDIA/Hugging Face per their deployment terms); surfaced at deployment time from the shared catalog

**Typical project spend:** TODO — verify against Microsoft's Azure ML pricing page and the Azure Pricing Calculator before quoting. A defensible sizing needs (a) compute SKU + hours for training, (b) concurrent online-endpoint throughput and latency targets, (c) batch-scoring cadence and volume, (d) storage footprint for training data + model registry, (e) any commitment posture (Reservations / Savings Plan). POC workflows often sub-$500/month; production MLOps on midsize workloads commonly $5K–$50K/month; high-volume training (frontier models, deep CV, large forecasting fleets) reaches six figures monthly.

## Not the same as

| | What it is | Confuses with | Key distinction |
|---|---|---|---|
| **Azure Machine Learning** (this note) | ML-lifecycle platform — training, pipelines, registry, AutoML, Designer, MLOps for custom ML models | [[Microsoft Foundry]] | **Different shape of workload; both in Microsoft's portfolio, neither deprecated.** Azure ML = ML lifecycle (train, register, deploy, monitor, retrain). Foundry = gen-AI **app-and-agent factory** (prompting, grounding, evaluation, agents). Azure ML sits under Microsoft's Foundry-umbrella branding but retains its own portal, SDK, and docs — Microsoft's decision guidance is in the Foundry documentation hub, not a separate studio-choice article. |
| **[[Microsoft Foundry]]** | Gen-AI app-and-agent factory — Foundry Models, Foundry Agent Service, Foundry IQ, Foundry Tools, Foundry Control Plane | Azure ML | See above. The two share the Foundry Models catalog and coexist under the Microsoft Foundry umbrella. Customers building LLM chatbots / RAG apps / multi-agent workflows land in Foundry; customers training or operationalizing custom ML models land in Azure ML. New gen-AI app development should start in Foundry / Microsoft Agent Framework, not in Azure ML's (retiring) prompt flow. |
| **[[Azure OpenAI Service]]** | OpenAI models hosted in Azure | Azure ML | Different workload. AOAI is inference-only for OpenAI's models. Azure ML is for training/deploying **your own** models. AOAI does not train models (only fine-tuning on supported OpenAI models); Azure ML does not host OpenAI's frontier models. Coexist cleanly. |
| **[[Copilot Studio]]** | Low-code conversational agent builder | Azure ML | Totally different scope. Copilot Studio = citizen-dev chatbots on the Power Platform runtime. Azure ML = code-first ML engineering. No meaningful overlap. |
| **[[Azure Synapse Analytics]]** | Analytics + data-engineering platform with Spark | Azure ML | Synapse is the **data platform**; Azure ML is the **model platform**. They integrate — Azure ML can attach Synapse Spark pools for Spark-backed training jobs. Customers whose data already lives in Synapse/Fabric OneLake stay there for feature engineering and ship trained models from Azure ML. |
| **[[Microsoft Fabric]]** | Unified data + analytics + real-time platform (OneLake, warehouses, data science) | Azure ML | Fabric includes a Data Science experience that overlaps with Azure ML on the "notebook + run experiments + MLflow" slice. **Fabric Data Science is typically for analysts working in-Fabric on OneLake data**; Azure ML is the heavier MLOps platform. Microsoft has not announced Azure ML deprecation; expect a long coexistence. |
| **Databricks on Azure** | Third-party ML + data platform | Azure ML | Databricks is an ISV offering sold through Azure Marketplace. Customers with existing Databricks investment typically keep training there and may still use Azure ML for managed endpoints or governance. No Microsoft-published "migrate to Azure ML" story. |
| **Azure ML v1 (`azureml-api-1`)** | Legacy SDK + API surface | Azure ML v2 (current) | v1 is legacy; v2 is the current SDK (`azure-ai-ml` Python package, `az ml` CLI v2). New projects should use v2; Microsoft docs distinguish via the `azureml-api-2` moniker. |

**Rule of thumb:** if the customer's use case is "train and operationalize our own models with MLOps" → **Azure ML**. If it's "build an LLM-powered app / agent / chatbot with managed RAG + evals" → **[[Microsoft Foundry]]**. If it's "consume OpenAI models with enterprise controls" → **[[Azure OpenAI Service]]**. Customers doing *both* classical ML *and* gen-AI often end up running Azure ML and Foundry side-by-side under the shared Foundry-umbrella branding — that's the supported path.

## Where it surfaces

- **Azure portal** → AI + Machine Learning → Azure Machine Learning
- **ml.azure.com** — standalone Azure ML studio (UI for notebooks, runs, endpoints, Designer, AutoML)
- **Python SDK v2** — `azure-ai-ml` package
- **Azure CLI v2** — `az ml` command family
- **Azure Resource Manager REST APIs** — `/providers/Microsoft.MachineLearningServices/`
- **VS Code extension** — Azure ML extension (notebooks, compute, remote exec)
- **GitHub Actions / Azure DevOps** — native tasks for Azure ML jobs and deployments
- **MLflow** — Azure ML workspace acts as an MLflow tracking server

## Recommended companions

Azure ML doesn't land alone — these are the typical attachments:

- [[Azure Storage]] + [[Azure Data Lake Storage]] for training-data lake and model-artifact storage
- Azure Key Vault for credential management (required for VNet-integrated deployments)
- [[Azure Monitor]] + Application Insights for inference telemetry, drift detection, endpoint health
- [[Azure Synapse Analytics]] or [[Microsoft Fabric]] for upstream feature engineering on large datasets
- [[Microsoft Purview]] for data-catalog registration and lineage across training data assets
- [[Azure Arc]] for hybrid training (customers wanting training jobs on on-prem GPUs governed through Azure)
- [[Azure Reservations]] + [[Azure Savings Plan for Compute]] for cost optimization on steady-state compute

## VAR positioning

- **Azure consumption deal, no seat SKU.** Like [[Microsoft Foundry]] and [[Azure OpenAI Service]], Azure ML monetizes purely as Azure consumption. VAR margin comes from (a) sizing compute + committing (Reservations, Savings Plans, low-priority/spot strategies), (b) MLOps services engagements (pipeline setup, CI/CD integration, monitoring instrumentation), and (c) responsible-AI / governance advisory for regulated customers. No per-seat upsell; this is a platform-services motion.
- **The "Azure ML vs Microsoft Foundry" question is a real VAR conversation.** Customers confused by Microsoft's overlapping AI portfolio will ask which platform to adopt. The accurate framing is **workload shape**: ML lifecycle (training, pipelines, registry, MLOps, AutoML, Designer) → Azure ML; gen-AI app + agents (Foundry Models, Foundry Agent Service, Foundry IQ, prompting, grounding, evaluation) → Foundry. Both sit under the Microsoft Foundry umbrella branding; neither is deprecated. Avoid positioning one as "dead" or "successor" — Microsoft hasn't said that. Customers doing both run both.
- **Classical-ML use cases are alive and well.** Forecasting, demand prediction, fraud scoring, customer-churn, computer-vision training, predictive maintenance, pricing optimization — these workloads aren't going to LLMs. They stay on classical ML and are a significant share of real Azure ML demand. Don't let the gen-AI news cycle drag the conversation to Foundry when the customer's workload is supervised-learning-on-tabular-data.
- **MLOps maturity is the upsell ladder.** Customers start with "run a notebook in the cloud" and move through experiments → tracked runs → model registry → managed endpoints → CI/CD → monitoring + drift detection + retraining. Each rung is a services engagement opportunity. Azure ML's MLflow-native, Git-native, DevOps-native posture means MLOps maturity work is concrete and billable rather than vaporware.
- **Data-gravity wins deals.** Customers whose data already lives in [[Azure Synapse Analytics]] or [[Microsoft Fabric]] OneLake have a strong pull to Azure ML because feature-engineering-to-training-to-deployment stays in one tenant, one billing account, one identity fabric. For Databricks-heavy customers, Azure ML is often the **deployment / endpoint management** layer even when training happens in Databricks.
- **Competitive landscape (primary peers):**
    - **AWS SageMaker** — the direct AWS equivalent; broader model-hosting catalog in AWS-shop accounts; weaker Microsoft-tenant integration
    - **Google Vertex AI** — deep BigQuery + data-platform integration; strong Gemini tie-in for customers mixing gen-AI with classical ML; weak in Microsoft-shop adoption
    - **Databricks Mosaic AI** — ML + gen-AI platform with strong data-platform tie-in; wins when data already lives in Databricks lakehouse; lacks Azure-tenant-native governance integration
    - **Open-source MLflow / Kubeflow on any K8s** — the DIY alternative; Azure ML's pitch is managed MLflow + managed pipelines + managed endpoints without the operational overhead
- **Positioning vs those competitors:** Azure ML's differentiator is **Microsoft-tenant-native governance + Azure-first data platform integration** — Entra ID for identity (no separate ML-tool identity to manage), Purview for data catalog + lineage, Synapse/Fabric for data, Azure Monitor for ops, consolidated Azure billing. For existing Microsoft-shop customers, that bundle is the decision. Where Azure ML loses: AWS-native or GCP-native accounts that don't want Microsoft-tenant gravity, and heavy Databricks accounts where the data platform's pull outweighs Microsoft's MLOps story.
- **Foundry integration is a narrative, not a migration.** Microsoft's Foundry documentation hub lists Azure ML as a component of the Microsoft Foundry umbrella, and the Foundry Models catalog is shared across both portals. That's umbrella framing, not absorption — Azure ML retains its own portal, SDK, docs tree, and roadmap. Don't tell Azure ML customers they "need to migrate to Foundry." The **exception** is gen-AI app development inside Azure ML's prompt flow — that **is** a genuine migration (to Microsoft Agent Framework under the Foundry umbrella), but it's a specific sub-feature retirement, not a platform displacement.

## Related

- [[Microsoft Azure]] — parent cloud platform
- [[Microsoft Foundry]] — adjacent gen-AI / agents platform under the same umbrella branding; shares the Foundry Models catalog with Azure ML, distinct studios (`ml.azure.com` vs `ai.azure.com`)
- [[Azure OpenAI Service]] — inference-only for OpenAI models; Azure ML trains custom models
- [[Azure Synapse Analytics]] — upstream data platform; Synapse Spark pools attach to Azure ML for Spark-backed training
- [[Microsoft Fabric]] — data + analytics platform; Fabric Data Science overlaps Azure ML on the notebook/experiment slice
- [[Azure Arc]] — hybrid training on on-prem GPUs governed through Azure
- [[Azure Monitor]] — inference telemetry, endpoint health, drift signals
- [[Microsoft Purview]] — data-catalog registration and training-data lineage

## External links

- [Azure Machine Learning documentation (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/machine-learning/)
- [Azure Machine Learning pricing](https://azure.microsoft.com/en-us/pricing/details/machine-learning/)
- [What is Azure Machine Learning?](https://learn.microsoft.com/en-us/azure/machine-learning/overview-what-is-azure-machine-learning)
- [Microsoft Foundry documentation hub (umbrella context)](https://learn.microsoft.com/en-us/azure/foundry/)
- [Microsoft Agent Framework (prompt-flow migration path)](https://learn.microsoft.com/en-us/agent-framework/)
