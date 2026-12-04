# Week 7: Linux CLI & AWS Cloud Foundations (`CLF-C02`)

> **Phase 2 — Linux & AWS Certified Cloud Practitioner (`CLF-C02`)**  
> **Official AWS Docs:** [EBS Volume Types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html) · [Amazon S3 Storage Classes](https://aws.amazon.com/s3/storage-classes/) · [AWS Console Signup](https://signin.aws.amazon.com/signup?request_type=register)  
> **Pluralsight Alignment:** *Linux Command Line: Getting Started* · *AWS CLF-C02: Cloud Foundations and Compute* · *AWS CLF-C02: Storage, Networking, and Databases*  

---

## Part 1: Linux Command Line & Networking

| Module | Core Topics & Commands |
| :--- | :--- |
| **Linux CLI Basics** | Shell navigation (`ls`, `pwd`, `cd`, `cat`, `less`, `man`), flags, piping (`\|`), redirection (`>`, `>>`) |
| **File System & Permissions** | Directory layout (`/etc`, `/var`, `/home`, `/tmp`), `mkdir`, `cp`, `mv`, `rm`, `chmod`, `chown` |
| **Network Connectivity** | `ping`, `curl`, `ss` / `netstat`, DNS lookup (`dig`, `nslookup`), HTTP testing ([`labs/week-07-linux-and-apis/http.restbook`](../../labs/week-07-linux-and-apis/http.restbook)) |
| **Bash Scripting** | `#!/bin/bash`, environment variables, conditionals, loops, and automation (also usable in **AWS CloudShell**) |

---

## Part 2: AWS Cloud Foundations & Compute (`CLF-C02`)

### 1. Cloud Service Models & On-Premises Comparison
| Model | Who Manages Infrastructure & OS? | What You Manage | Examples |
| :--- | :--- | :--- | :--- |
| **On-Premises** | You (high CapEx, manual scaling) | Everything (servers, power, OS, apps) | In-house data center |
| **IaaS** | AWS (physical servers, virtualization) | OS, middleware, runtime, apps, data | **Amazon EC2** |
| **PaaS** | AWS (hardware, OS, runtime, patching) | Your code, configuration, and data | **Amazon RDS**, Elastic Beanstalk |
| **SaaS** | Cloud provider manages everything | Using the software & user access | Gmail, Dropbox, Microsoft 365 |

### 2. AWS Shared Responsibility Model
- **Security *of* the Cloud (AWS):** Physical data centers, hardware, networking, hypervisor, and managed service patching.
- **Security *in* the Cloud (Customer):** Data encryption, IAM users/policies, strong passwords, Security Groups, OS/app updates on EC2.
- *Shift by Service:* On **EC2**, you patch the OS; on **RDS**, AWS patches the DB engine; on **Lambda**, AWS manages the entire runtime and scaling.

### 3. AWS Global Infrastructure
- **Regions:** Isolated geographic areas (e.g., `us-east-1` N. Virginia, `us-west-2` Oregon, `eu-west-1` Ireland) chosen for compliance, data residency, and proximity to users.
- **Availability Zones (AZs):** One or more discrete data centers with independent power, cooling, and networking inside a Region—deploy across multiple AZs for **High Availability (HA)** and automatic failover.
- **Edge Locations:** Global caching points outside Regions used by **Amazon CloudFront** and **AWS Global Accelerator** to minimize user latency.

### 4. AWS Well-Architected Framework & Cloud Adoption Framework (CAF)
- **Well-Architected Pillars:** Operational Excellence · Security · Reliability · Performance Efficiency · Cost Optimization *(+ Sustainability)*.
- **AWS CAF (6 Perspectives):** Business · People · Governance · Platform · Security · Operations.
- **Migration Strategies (3 R's + Tools):**
  - **Rehost (*Lift & Shift*):** Move as-is for speed (using **AWS Application Migration Service**).
  - **Replatform:** Minor cloud optimizations (e.g., self-managed DB → **Amazon RDS**).
  - **Refactor:** Rearchitect for cloud-native serverless/microservices.
  - **Data Transfer:** **AWS Snowball** (physical device for offline TB/PB transfers) vs. **AWS DMS** (online continuous DB replication).

### 5. AWS Compute Services
| Service | Type | Best Use Case | Pricing / Key Notes |
| :--- | :--- | :--- | :--- |
| **Amazon EC2** | Virtual Servers (IaaS) | Full OS control, web apps, databases | General Purpose, Compute/Memory/Storage Optimized, Accelerated (GPU). **Pricing:** On-Demand, Reserved (up to 75% off), Savings Plans, Spot (interruptible) |
| **Amazon ECS** | Container Orchestration | Running Docker containers at scale on EC2 or Fargate | Uses **Tasks** as execution units |
| **Amazon EKS** | Managed Kubernetes | Teams already using Kubernetes (`pods`, `nodes`, control plane) | Multi-environment portability |
| **AWS Fargate** | Serverless Containers | Run ECS/EKS containers without managing EC2 nodes | Pay for vCPU & memory per task while running |
| **AWS Lambda** | Serverless Functions | Event-driven code (file uploads, APIs, triggers) | Billed per millisecond of execution; auto-scales |
| **CloudFormation / Outposts** | IaC / Hybrid | JSON/YAML infrastructure templates / AWS hardware on-prem | Eliminates manual console drift; low-latency on-prem compute |

---

## Part 3: AWS Storage, Networking & Databases (`CLF-C02`)

### 1. EC2 Storage Options & EBS Volume Types
| Storage | Scope & Persistence | Performance & Cost | Best Use Case |
| :--- | :--- | :--- | :--- |
| **Amazon EBS** | Persistent block storage (1 AZ, survives instance stop) | High IOPS or throughput; **Incremental Snapshots** (cross-region copyable) | Databases, ERP/CRM, boot volumes |
| **Amazon EFS** | Managed, auto-scaling shared file system across multiple EC2s | Scales automatically; pay per GB used | CMS, web serving, shared dev/test & analytics |
| **Instance Store** | **Ephemeral** block storage attached to host | Ultra-high I/O; **free** (included in instance); lost on stop/terminate | Caches, buffers, temporary scratch data |

- **EBS Volume Types** ([AWS Docs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html)):
  - **SSD (High IOPS / Transactional):** `gp3` / `gp2` (General Purpose), `io2` / `io1` (up to 64,000 IOPS; supports **EBS Multi-Attach**), `io2 Block Express` (up to 256,000 IOPS).
  - **HDD (High Throughput / Streaming):** `st1` (Throughput Optimized — big data, logs), `sc1` (Cold HDD — lowest cost infrequent access). *(Multi-Attach not supported on HDD).*

### 2. Amazon S3 & Storage Classes
- **Core Concepts:** Object storage (**11 nines / 99.999999999% durability**); globally unique bucket names; objects contain **data + unique key + metadata**; **default encryption** & **Block Public Access** enabled by default; **Versioning** & **Lifecycle Policies**; secured via **Bucket Policies** & **IAM Policies** (default deny-all).
- **S3 Storage Classes** ([AWS Storage Classes](https://aws.amazon.com/s3/storage-classes/)):
  - **S3 Standard:** Frequently accessed data, multi-AZ, low latency.
  - **S3 Intelligent-Tiering:** Unpredictable access patterns; auto-moves objects between tiers with no performance impact.
  - **S3 Standard-IA:** Infrequent access, rapid retrieval when needed (has retrieval fee).
  - **S3 One Zone-IA:** Stored in **1 AZ only**; lower cost, for reproducible secondary backups.
  - **S3 Glacier Instant Retrieval:** Archive with **millisecond** retrieval.
  - **S3 Glacier Flexible Retrieval:** Archive accessed 1–2×/year; free bulk retrieval options.
  - **S3 Glacier Deep Archive:** Lowest cost for 7–10+ year compliance retention (**up to 12 hours** retrieval).

### 3. Specialized Storage, Hybrid & Backup
- **Amazon FSx:** Managed Windows file systems with native Windows features.
- **AWS Elastic Disaster Recovery:** Rapid failover & business continuity (pay only for actively replicated servers).
- **AWS Storage Gateway:** Hybrid bridge connecting on-prem to AWS — **S3 File Gateway**, **Volume Gateway** (*Stored* & *Cached* modes), **Tape Gateway**, and **FSx File Gateway**.
- **AWS Backup:** Centralized, automated, policy-driven backups & cross-region/cross-account recovery across EC2, EBS, RDS, DynamoDB, EFS, FSx, and Storage Gateway.

### 4. Content Delivery & Networking
- **Amazon CloudFront (CDN):** Caches static/dynamic content at **Edge Locations** (1st TB free on Free Tier); integrates with **AWS Shield** (DDoS) & **AWS WAF**.
- **AWS Global Accelerator:** Uses AWS's congestion-free global backbone (not caching) with **2 static public IPs** and automatic failover for global/multi-region low-latency traffic.
- **Amazon VPC (Virtual Private Cloud):**
  - **Public Subnets** (route to **Internet Gateway**) vs. **Private Subnets** (internal resources like databases).
  - **Security Groups** (Instance-level, **stateful** — return traffic auto-allowed) vs. **Network ACLs / NACLs** (Subnet-level, **stateless** — separate inbound & outbound rules).
- **Amazon Route 53 (DNS):** Domain registration, health checks & DNS failover, private VPC DNS, and routing policies (Simple, Geolocation, Latency-based, Weighted).
- **Hybrid Networking:** **AWS Direct Connect** (dedicated private fiber, high bandwidth, bypasses public internet) vs. **AWS VPN** (*Site-to-Site VPN* for networks, *Client VPN* for remote users over encrypted public internet).

### 5. AWS Database & Migration Services
| Service | Database Type | Key Characteristics & Best Use Cases |
| :--- | :--- | :--- |
| **Amazon RDS** | Managed Relational (SQL) | Supports MySQL, PostgreSQL, MariaDB, Oracle, SQL Server; **Multi-AZ** (HA failover) & **Read Replicas** (offload read traffic) |
| **Amazon DynamoDB** | Managed NoSQL (Key-Value/Doc) | Single-digit millisecond latency, auto-scaling, multi-region; ideal for e-commerce carts, gaming, IoT |
| **Amazon MemoryDB for Redis** | In-Memory (RAM) | Microsecond latency, Multi-AZ durability; session stores, real-time analytics, leaderboards *(also **ElastiCache**)* |
| **Amazon Neptune** | Graph Database | Connected relationships; fraud detection, recommendation engines |
| **AWS DMS & SCT** | Migration Tools | **DMS** (homogeneous & heterogeneous live replication, minimal downtime) + **SCT** (converts source schemas/procedures to AWS-compatible targets) |
