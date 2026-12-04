# Week 9: AWS Monitoring, Security & Pricing (`CLF-C02`)

> **Phase 2 — AWS Certified Cloud Practitioner (`CLF-C02`)**
> **Official AWS Links:** [AWS Health Dashboard](https://health.aws.amazon.com/health/status) · [AWS Marketplace](https://aws.amazon.com/marketplace) · [AWS Professional Services](https://aws.amazon.com/professional-services/) · [AWS Activate for Startups](https://aws.amazon.com/startups#start)
> **Pluralsight Alignment:** *AWS Certified Cloud Practitioner (CLF-C02): Monitoring, Security, and Pricing*
> **Academy Guide:** *Week9_Core_Compute_Storage_Networking.pptx*

---

## Part 1: Auditing, Monitoring & Logging

### 1. CloudWatch vs. CloudTrail (Key Exam Distinction)
| Service | Primary Purpose | Key Details & Exam Tips |
| :--- | :--- | :--- |
| **Amazon CloudWatch** | **Observability & Metrics:** Tracks resource/app health over time | • Dashboards (manual Save by default), **Alarms**, and **Log Groups**.<br>• **Important:** Log groups **never expire by default**—set retention policies to control costs.<br>• Install **CloudWatch Agent** on EC2 to collect OS-level metrics (free memory, disk space %). |
| **AWS CloudTrail** | **Accountability & API Auditing:** Records activity in your AWS account | Shows *who* or what made a request, which action was taken, and when. Trails log management events by default; enable data events separately for supported resource activity such as S3 object operations. |

### 2. Resource Organization, Health & Auditing
- **Tags & AWS Systems Manager:** Key-value pairs (`Environment: Production`) used to filter CloudWatch dashboards, Cost Explorer, and Budgets. **Systems Manager** groups AWS + on-prem resources, runs automated commands (**Run Command**), and stores secrets in **Parameter Store**.
- **AWS Health Dashboard & Health API:** Best source for real-time AWS service/region outages affecting your account.
- **AWS Trusted Advisor:** Best-practice recommendations across cost optimization, performance, service quotas, fault tolerance, operational excellence, and security. Available checks depend on the current AWS Support plan; see the current support page before relying on plan details.
- **AWS Config:** Backbone of configuration auditing—evaluates resources against rules and alerts on non-compliance (*detective*, not preventive; use IAM to prevent).
- **AWS Audit Manager & Well-Architected Tool:** Audit Manager centralizes Config/security evidence into compliance reports (HIPAA, NIST); Well-Architected Tool assesses workloads against the 6 pillars.
- **Business & End-User Services (Distractor Awareness):**
  - **Amazon Connect:** Cloud-based contact/call center.
  - **Amazon WorkSpaces:** Managed virtual desktops for remote employees.
  - **Amazon AppStream:** Streams desktop applications as SaaS via a web browser.

---

## Part 2: Security, Compliance & Governance (Largest `CLF-C02` Domain)

### 1. Shared Responsibility & Least Privilege
- **Customer = Security *IN* the Cloud:** Data, IAM access, encryption (client-side, server-side, in-transit), EC2 OS patching, VPC firewalls.
- **AWS = Security *OF* the Cloud:** Data centers, physical hardware, network fabric, hypervisor, and managed service patching (e.g., RDS engine).
- **IAM (Identity & Access Management):**
  - Grant only minimum permissions needed (**Principle of Least Privilege**).
  - Prefer **IAM Roles** (short-lived, auto-rotating credentials) over long-lived IAM User access keys; always enable **MFA** on root and IAM users.
  - **IAM Identity Center:** Centralized Single Sign-On (SSO) mapped to IAM roles.
  - **IAM Access Analyzer** (detects external/unused access) & **IAM Policy Simulator** (test policies before applying).

### 2. Secrets, Encryption & Network Defense
- **Encryption at Rest:** `S3` encrypts by default (`SSE-S3`); `EBS` and `RDS` use **AWS KMS** *(cannot encrypt an existing unencrypted RDS instance—must copy & encrypt the copy)*. **AWS CloudHSM** provides dedicated HSMs; its current `hsm2m.medium` type is FIPS 140-3 Level 3 certified. **Amazon Macie** helps discover sensitive data in S3.
- **Encryption in Transit:** AWS provides network-layer encryption for supported traffic and infrastructure, but this does not replace application-level encryption. Use **TLS** for service-to-service connections and **HTTPS / TLS** for public endpoints; **AWS Certificate Manager (ACM)** helps provision and manage certificates.
- **Parameter Store vs. Secrets Manager:** Both can store protected configuration values. Parameter Store does not provide automatic secret rotation; Secrets Manager supports rotation workflows for supported secrets.
- **Network Security:** **Security Groups** (instance-level, *stateful*) · **NACLs** (subnet-level, *stateless*) · **AWS Network Firewall** (deep VPC inspection) · **AWS WAF** (SQLi/XSS on ALB/API Gateway/CloudFront) · **AWS Shield** (DDoS: *Standard* free, *Advanced* 24/7 response team) · **AWS Firewall Manager** (centralizes WAF, Shield, and Network Firewall).

### 3. Security Services & Security Hub
| Service | Exact Role |
| :--- | :--- |
| **AWS Trusted Advisor** | Provides **best-practice advice** (MFA, open SGs, public snapshots, service limits) |
| **Amazon GuardDuty** | **Detects active threats** using ML on CloudTrail, VPC Flow Logs, and DNS logs |
| **Amazon Detective** | **Investigates past security events** using ML to trace root cause and blast radius |
| **Amazon Inspector** | **Scans compute workloads** (EC2, Lambda, containers) for software/network CVEs |
- **AWS Security Hub:** Aggregates and prioritizes findings across GuardDuty, Inspector, Macie, Config, Firewall Manager, and Access Analyzer across accounts.

### 4. Multi-Account Governance & Compliance
- **AWS Organizations:** Central management of multiple AWS accounts with **Consolidated Billing** (shared bulk discounts/RI capacity) and **Service Control Policies (SCPs)** (hard guardrails that *prevent* actions across accounts/OUs and cannot be overridden by IAM).
- **AWS Control Tower:** Automates multi-account landing zones with preconfigured Config rules and SCP guardrails.
- **AWS Artifact:** Portal to download AWS compliance reports/agreements (HIPAA, GDPR, FedRAMP) for auditors.
- **AWS STS (Security Token Service):** Grants temporary, limited-privilege credentials.

---

## Part 3: Pricing, Billing & Support (12% of `CLF-C02`)

### 1. Cloud Economics & Compute/Storage Cost Optimization
- **TCO & 6 Cloud Advantages:** Trade fixed CapEx for variable OpEx · Massive economies of scale · Stop guessing capacity (`Auto Scaling`) · Increase speed & agility · Stop spending on data centers · Go global in minutes. *(Cost optimization also reduces carbon footprint).*
- **Compute Cost Controls:**
  - **Auto Scaling + Right-Sizing** (guided by **AWS Compute Optimizer** using CloudWatch metrics).
  - **Reserved Instances (1–3 yr):** Up to **72% discount** (*Standard*, *Convertible*, *Scheduled*).
  - **Spot Instances:** Up to **90% discount** using spare AWS capacity—use only for fault-tolerant, interruptible workloads.
  - **Serverless (`Lambda` / `Fargate`):** Pay only for execution time/resources used.
- **Storage & Data Transfer Costs:**
  - **S3 Cost Tools:** Match data to **S3 Storage Classes** (including `S3 Express One Zone` for single-ms latency), automate transitions with **S3 Lifecycle** rules or **S3 Intelligent-Tiering**, and audit org-wide buckets with **S3 Storage Lens**.
  - **Data Transfer Spectrum (Cheapest → Most Expensive):** Inbound from internet (**Free**) / Same AZ (**Free**) → Cross-AZ → Cross-Region → **Outbound to public internet** (most expensive; 1st 100 GB free on Free Tier).

### 2. Cost Management Tools (4 Stages)
1. **Assess Potential Costs:** **AWS Pricing Calculator**
2. **Set Safety Nets:** **AWS Budgets** (alerts at actual/forecasted spend thresholds, e.g., 85% of \$10/mo)
3. **Monitor & Project Actuals:** **AWS Cost Explorer** (visual dashboard + month-end forecasts, filterable by **tags**)
4. **Granular Historical Analysis:** **AWS Cost and Usage Reports (CUR)** (most detailed line-item data exported to S3)
- *Multi-Account:* **AWS Billing Conductor** creates custom billing groups and cost-center chargebacks.

### 3. AWS Support Plans & Additional Support
- **Course-era exam framing:** Know that support plans differ in technical support access, response targets, Trusted Advisor checks, and access to architectural guidance. The course transcript uses older plan names and fixed monthly prices.
- **Current AWS plans and pricing change over time.** Use the [current AWS Support pricing page](https://aws.amazon.com/premiumsupport/pricing/) for plan names, fees, and service levels instead of treating historical course prices as current.
- **Other Support Offerings:** **AWS IQ** (marketplace for AWS-certified professionals) · **AWS Managed Services (AMS)** (operational support) · **AWS Professional Services** (AWS consultants) · **AWS Activate** (startup credits and support).

---

## Part 4: Academy Week 9 Core Compute, Storage & Networking Recap
- **Compute:** `EC2` · `AWS Lambda` · `ECS / EKS / Fargate` · `ELB & Auto Scaling`
- **Storage:** `S3` · `EBS` · `EFS` · `RDS / DynamoDB`
- **Networking:** `VPC` (Public vs. Private Subnets, Route Tables, IGW, NAT Gateway, Security Groups vs. NACLs) · `CloudFront` · `Route 53`

---

## Official AWS Documentation

### Monitoring, Logging & Auditing
- [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) · [CloudTrail event types](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html)
- [AWS Health](https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html) · [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html) · [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [AWS Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/what-is.html) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)

### Security, Identity & Governance
- [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/) · [IAM security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html) · [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) · [Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html)
- [AWS CloudHSM compliance validation](https://docs.aws.amazon.com/cloudhsm/latest/userguide/fips-validation.html)
- [VPC security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) · [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html) · [AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)
- [Service Control Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) · [AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html) · [AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html)

### Pricing, Billing & Support
- [AWS Pricing Calculator](https://calculator.aws/) · [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) · [Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html)
- [Cost and Usage Reports](https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html) · [Current AWS Support pricing](https://aws.amazon.com/premiumsupport/pricing/)

> **Study note:** Service features, support offerings, and prices can change. Use these AWS pages to confirm current behavior; use the course-aligned sections above for the concepts emphasized in the Week 9 material.
