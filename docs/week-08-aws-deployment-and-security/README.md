# Week 8: AWS Deployment, Migration, AI Services & Security (`CLF-C02`)

> **Phase 2 — AWS Certified Cloud Practitioner (`CLF-C02`)**  
> **Official & Course Links:** [Decoupling Microservices (AWS Prescriptive Guidance)](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-integrating-microservices/decouple-messaging.html) · [Course Demo Repo (`pluralsight-cloud`)](https://github.com/pluralsight-cloud/AWS-Certified-Cloud-Practitioner-CCP-CLF-C02)  
> **Pluralsight Alignment:** *AWS Certified Cloud Practitioner (CLF-C02): Deployment, Migration, and AI*  

---

## Part 1: Development, Messaging & Deployment

### 1. CI/CD & AWS Developer Tools
- **Continuous Integration (CI):** Merging small code changes frequently (at least daily), building and running automated tests locally/in CI to catch bugs early.
- **Continuous Deployment (CD):** Automatically packaging, testing, and deploying validated changes to production.
- **AWS CI/CD Suite:**
  | Service | Role in Pipeline |
  | :--- | :--- |
  | **AWS CodeCommit** | Managed private Git source control repository |
  | **AWS CodeBuild** | Managed build service: compiles code, runs tests, produces deployable packages/Docker images |
  | **AWS CodeDeploy** | Automates deployments to EC2, Lambda, and on-premises servers |
  | **AWS CodePipeline** | End-to-end orchestrator connecting Source → Build → Test → Deploy |
- **Developer Tools:**
  - **AWS CloudShell:** Browser-based Linux shell with AWS CLI v2 preinstalled (`aws s3 mb`, `aws s3 cp`, `aws s3 ls`).
  - **AWS Cloud9:** Browser-based IDE (backed by EC2) with Python, Node.js, Git, Docker, and AWS CLI preconfigured.
  - **AWS CodeArtifact:** Managed artifact repository for approved third-party (`npm`, `Maven`, `pip`) and internal packages.

### 2. Decoupling, Messaging & Workflow Orchestration
- **Tight vs. Loose Coupling:** Tightly coupled monoliths fail together; loosely coupled microservices communicate via queues, notifications, and events so one slow/offline component never crashes the system.
- **Messaging & Event Services:**
  | Service | Pattern & Key Exam Distinctions |
  | :--- | :--- |
  | **Amazon SQS** | **Pull-based** distributed message queue for **decoupling**.<br>• **Standard Queue (Default):** Best-effort ordering, *at-least-once* delivery (occasional duplicates).<br>• **FIFO Queue:** Strict First-In-First-Out ordering, *exactly-once* processing (ideal for banking/orders).<br>• **Long Polling vs. Short Polling:** **Long polling** waits for a message or timeout, eliminating costly empty responses (preferred). |
  | **Amazon SNS** | **Push-based Pub/Sub:** Publishers send to a **Topic**; subscribers receive SMS, push notifications, or **plain-text** emails. |
  | **Amazon SES** | **Richly formatted HTML emails** (marketing campaigns, order confirmations, open/click tracking)—unlike SNS plain text. |
  | **Amazon EventBridge** | **Event-driven architecture:** Routes state changes (from EC2, CloudWatch, CloudTrail) via rules to targets (Lambda, SNS), plus **scheduled cron rules**. |
  | **AWS Step Functions** | **Visual serverless workflow orchestrator:** Chains Lambda functions sequentially, in parallel, or with error-handling/branching logic. |

### 3. IaC, PaaS & Distributed Tracing
- **AWS CloudFormation:** Infrastructure as Code (**YAML/JSON templates**) creating consistent **Stacks** across dev/test/prod (free to use; pay only for provisioned resources).
- **AWS Elastic Beanstalk:** Fastest PaaS way to deploy web apps (Python, Node.js, Java, .NET, PHP, Go, Docker)—upload code and Beanstalk provisions EC2, RDS, S3, ELB, Auto Scaling, OS patches, and CloudWatch health checks.
- **AWS X-Ray:** Distributed tracing & **Service Map** showing end-to-end latency (milliseconds) and faults/errors across microservices.

---

## Part 2: Migration & Data Transfer Services

| Service | Purpose & Key Exam Distinctions |
| :--- | :--- |
| **AWS Snow Family** | Offline physical data transfer when network bandwidth is insufficient:<br>• **Snowcone:** Portable, rugged, fits in a backpack (**8 TB HDD / 14 TB SSD**), edge/military locations.<br>• **Snowball:** **10+ TB** physical storage appliance.<br>• **Snowball Edge:** **10+ TB** + **onboard compute** for local processing.<br>• **Snowmobile:** Truck-towed shipping container for **10+ PB** datasets. |
| **AWS DMS & SCT** | **DMS** migrates databases (EC2, on-prem, RDS) with continuous replication and minimal downtime.<br>**SCT** converts schemas/code between *different* engines (e.g., Oracle → Aurora MySQL, SQL Server → Aurora PostgreSQL). |
| **AWS Transfer Family** | Managed B2B file transfer into S3/EFS using **SFTP, AS2, FTPS, FTP** (`SFTP GET` / `PUT`). |
| **AWS DataSync** | Automated, encrypted **online** transfer of terabytes over the network (`NFS`, `SMB`, object stores → S3, EFS, FSx). |
| **Application Discovery Service** | Collects on-prem server inventory, OS, CPU/RAM/disk utilization, and network dependencies via **agents** or a **VMware vCenter agentless collector**. |
| **Application Migration Service** | Automated **lift-and-shift (rehost)** continuous replication via AWS Replication Agent (free for 90 days). |
| **AWS Migration Hub** | Central dashboard integrating Discovery, Application Migration, and DMS to plan, group, and track migrations. |

---

## Part 3: AI, Machine Learning & Analytics

### 1. Analytics & Big Data
| Service | Category | Key Exam Use Cases |
| :--- | :--- | :--- |
| **Amazon Redshift (& Serverless)** | Data Warehouse (**OLAP / MPP**) | Petabyte-scale BI reporting and complex parallel SQL queries across S3 data lakes |
| **Amazon Kinesis Data / Video Streams** | Real-Time Streaming | Continuous ingestion into **shards** (24h default, max 365d retention) for custom EC2/Lambda consumers |
| **Amazon Kinesis Data Firehose** | Streaming ETL | **Captures, transforms (Lambda), and loads** streaming data directly into S3, Redshift, or OpenSearch (no shards/retention) |
| **Amazon Athena** | Serverless SQL on S3 | Interactive SQL queries directly on S3 data (logs, CloudTrail, billing reports); pay per query/TB scanned |
| **AWS Glue** | Serverless ETL & Data Catalog | Crawls S3/RDS/DynamoDB to build a metadata **Data Catalog**, cleans/deduplicates, and loads data |
| **AWS Data Exchange** | Third-Party Data Marketplace | Subscribe to 3,500+ external datasets (financial, healthcare, weather) or publish your own |
| **Amazon EMR** | Managed Big Data | Petabyte-scale processing using **Apache Spark, Hive, Presto, Hadoop** |
| **Amazon OpenSearch** | Managed Search & Log Analytics | Managed Elasticsearch + **Logstash** + **Kibana** dashboards for log/security/app analytics |
| **Amazon MSK** | Managed Apache Kafka | Managed Kafka clusters for real-time event streaming pipelines |
| **Amazon QuickSight** | Business Intelligence (SaaS) | Interactive dashboards, charts, and heat maps from AWS and on-prem data |

### 2. Machine Learning & AWS AI Services
- **Amazon SageMaker:** End-to-end managed ML platform (data prep & bias detection, built-in/custom models, optimized training, automatic tuning, EC2/serverless/edge deployment).
- **Managed AI Services (Key Exam Distinctions):**
  | Service | Capability |
  | :--- | :--- |
  | **Amazon Kendra** | **Intelligent NLP Search:** Query unstructured/semi-structured docs (S3, SharePoint, Google Drive, GitHub, PDF, Word) using natural language |
  | **Amazon Lex** | **Conversational Chatbots:** Voice (ASR) and text (NLU) bots integrated with Lambda |
  | **Amazon Polly** | **Text-to-Speech (TTS):** Neural deep-learning voices outputting MP3/audio streams |
  | **Amazon Comprehend** | **NLP & Sentiment Analysis:** Extracts key phrases, entities, language, topics, and sentiment from text/reviews |
  | **Amazon Textract** | **Document OCR:** Extracts text, tables, and form fields from scanned PDFs, receipts, and IDs |
  | **Amazon Transcribe** | **Speech-to-Text (ASR):** Converts audio files or live streams into text transcripts |
  | **Amazon Translate** | **Language Translation:** Neural translation across 70+ languages with custom terminology |
  | **Amazon Rekognition** | **Image & Video Analysis:** Object/label detection, text-in-image, celebrity recognition, facial analysis/liveness, and content moderation |

---

## Part 4: AWS Security & Governance (Academy Week 8 Focus)
- **IAM (Identity & Access Management):** Least-privilege Users, Groups, Roles, and Policies (avoid root user; use IAM Roles for EC2/Lambda/Bedrock).
- **Governance & Compliance:** **AWS Organizations & SCPs**, **AWS CloudTrail** (API audit logs), **AWS Config** (resource compliance).
- **Threat Detection & Protection:** **Amazon GuardDuty**, **AWS Shield** (DDoS), **AWS WAF**, **AWS KMS** (encryption keys), **AWS Secrets Manager**.
- **Agentic AI Bridge:** Previewing **Amazon Bedrock** for secure, IAM-governed access to Claude foundation models in Phase 3.
