import os
import json
import time
import numpy as np
from src.pipeline import Pipeline
from src.retriever import retrieve

# -----------------------------------------------------------------------------
# EXPANDED CALIBRATION & SENSITIVITY CORPUS
# Includes core gold passages + realistic enterprise distractors for realistic N
# -----------------------------------------------------------------------------
CORPUS = [
    # --- GOLD ENTITY 1: Kinaxis ---
    # Chunk 0: Role & Cloud Intern Spec
    "Job Description - Associate Cloud Engineer At Kinaxis, who we are is grounded in our common belief that people matter. Each one of us plays an important part in accomplishing our work, building our culture and making a global impact. Every day, we're empowered to work together to help our customers make fast, confident planning decisions. This is how we create a better planet - for each other, for our customers and for generations to come. Our cloud-based platform Maestro ensures that the products we need - everything from medicine and cars to day-to-day items make it to market and into our hands when we need them with minimal ecological footprint. We make the world better, and you too can! Grab the opportunity now! Here's what we offer: About the role: The Data & Analytics team drives Kinaxis' transformation into a data-driven organization. By designing and governing scalable, modern data architectures, we empower stakeholders across the enterprise with trustworthy, timely, and actionable insights. We're seeking a motivated Cloud Data Engineer Intern to join our team! What you will do: Build, optimize, and maintain secure, scalable data pipelines across multiple environments (AWS, Azure, GCP). Ensure pipelines are resilient and capable of handling complex integration patterns from both internal and external sources. Apply software engineering best practices including version control, CI/CD, testing, and monitoring. Assist with platform configuration and management.",
    
    # Chunk 1: Conversion & Salary
    "Perform data validation, cleansing, and transformation to improve data quality and consistency. Identify and troubleshoot data integration issues, bottlenecks, and anomalies. Work closely with cross-functional teams, such as Data Scientists and BI Analysts, to understand data requirements and deliver appropriate solutions. Communicate effectively to stakeholders on data pipeline progress and challenges. What we are looking for: Pursuing a degree in Computer Science, Engineering, Mathematics, or a related field. Exposure to modern data engineering techniques, either through coursework, personal projects, or academic experience. Exposure to SQL, Python, or data pipeline tools such as Airflow or dbt. Exposure to BI tools such as Power BI and/or Looker is an asset. Knowledge of databases and data modeling concepts. Familiarity with cloud technologies and modern data platforms is an asset. Ability to learn and adapt to new technologies and processes. Excellent problem-solving skills and attention to detail. Strong communication and collaboration skills. Conversion Eligibility Criteria: CGPA 8.0 or above with no outstanding arrears. Full-Time Salary (CTC): INR14,03,046 per annum (Including Retirement and Bonus 8%).",
    
    # Chunk 2: Perks & Benefits
    "What we have to offer: Flexible vacation. Training and development. Parental leave top-up. Health and wellness programs. Company bonus plan. Employee assistance program. Employee share purchase plan. Culture ambassador group. Comprehensive benefit package that varies by country. Active social committee. Competitive pay. Inclusion and diversity committee. Work from home options if the role permits it. Kinaxis day off (Every month's third Friday off). For more information, visit the Kinaxis web site at www.kinaxis.com or the company's blog at http://blog.kinaxis.com.",
    
    # --- GOLD ENTITY 2: TechNova ---
    # Chunk 3: Role & Compensation
    "Job Description - Cloud Engineer At TechNova, we build the future of decentralized infrastructure. Our blockchain-based solutions ensure secure data transfer globally. We are looking for a Cloud Engineer to scale our Kubernetes clusters and maintain 99.99% uptime. What you will do: Manage and orchestrate Kubernetes clusters across multiple regions. Automate deployments using Terraform and Ansible. Monitor system health with Prometheus and Grafana. What we are looking for: Minimum 2 years of experience in DevOps or Cloud Engineering. Proficiency in Python and Go programming languages. Strong understanding of Linux system administration. Conversion Eligibility Criteria: Bachelor's degree and passing the internal TechNova coding assessment with >85%. Full-Time Salary (CTC): INR18,50,000 per annum (includes stock options).",
    
    # Chunk 4: Benefits & Stipend
    "TechNova Benefits: Unlimited PTO policy (subject to manager approval). TechNova HealthPlus coverage. Annual learning stipend of $2,000. Free gym membership. Bi-weekly team lunches. Hybrid work model requiring 2 days in office (Tuesdays and Thursdays). For more details, see our careers page at technova-careers.io.",
    
    # --- GOLD ENTITY 3: OmniCorp ---
    # Chunk 5: Senior Cloud Engineer
    "OmniCorp Enterprise Solutions - Senior Cloud Engineer Role. OmniCorp leads the industry in enterprise resource planning software. The Senior Cloud Engineer will oversee the migration of legacy on-premise servers to AWS. Key responsibilities include designing VPC architectures, managing IAM roles, and optimizing cloud spend. Requirements: 5+ years of AWS experience, AWS Solutions Architect Professional certification required. Expertise in Java and shell scripting. Salary: $150,000 USD base pay plus 15% annual performance bonus.",
    
    # Chunk 6: Perks & Wellness
    "OmniCorp Perks and Benefits: 401(k) matching up to 6%. Comprehensive medical, dental, and vision. 20 days of paid time off per year. OmniCorp wellness days (First Monday of every quarter). Fully remote work anywhere in the United States or Canada. Please apply at jobs.omnicorp.com.",
    
    # --- GOLD POLICY MEMO: Temporal Update ---
    # Chunk 7: RTO & Policy Memo
    "INTERNAL MEMO - CONFIDENTIAL. Date: October 1, 2026. To: All Kinaxis Employees. Subject: Updates to Work Location and Perks. This memo supersedes previous job descriptions and offers. Effective November 1, 2026, Kinaxis is implementing a mandatory Return-to-Office (RTO) policy. All employees must be in the office a minimum of 3 days a week. The previous 'work from home if the role permits it' policy is officially revoked. Additionally, the 'Kinaxis day off' (third Friday of the month) is being suspended until Q2 2027 to focus on the Maestro platform release. Thank you for your cooperation.",
    
    # --- GOLD AGGREGATION: Project Horizon ---
    # Chunk 8: Cross-entity venture
    "Project Horizon: Joint Venture Specifications. Project Horizon is a groundbreaking cross-industry initiative focused on unified supply chain data standards. The project is a collaboration between three leading technology firms: Kinaxis, TechNova, and OmniCorp. Dr. Aris Thorne has been appointed as the lead director for Project Horizon. Kinaxis will provide the Maestro platform backbone, TechNova will secure the transactions using their blockchain infrastructure, and OmniCorp will handle legacy ERP integrations. The project launch date is set for March 15, 2027.",
    
    # --- REALISTIC ENTERPRISE DISTRACTORS (Creates realistic N for needle-in-a-haystack) ---
    "ApexCloud Solutions: Lead SRE Role. ApexCloud provides resilient cloud automation services to Fortune 500 financial institutions. Responsibilities: Maintain multi-cloud observability using Datadog and OpenTelemetry. Design automated incident response playbooks using PagerDuty and Python. Qualifications: 4+ years of site reliability engineering experience. Deep expertise in Linux kernel tuning, eBPF, and network packet analysis. Full-time compensation: $165,000 USD with annual stock grants.",
    "ApexCloud Perks: Comprehensive dental and vision coverage. Apex wellness package includes home gym reimbursement up to $1,500 annually. Employees receive 25 days of paid annual leave plus floating holidays. Work format is hybrid with 1 day per week in the Seattle office.",
    "CyberShield Security Architecture Guide. CyberShield specializes in automated zero-trust security postures for multi-tenant SaaS environments. All production communications require mutual TLS (mTLS) with automated certificate rotation every 30 days via HashiCorp Vault. Administrative access mandates hardware security keys (FIDO2/WebAuthn) and session durations capped at 4 hours.",
    "DataVanguard Big Data Engineering Overview. DataVanguard designs high-throughput real-time streaming architectures using Apache Kafka and Apache Flink. Event streams are ingested into Snowflake and AWS S3 data lakes with Delta Lake formatting. Schema enforcement is handled via Protobuf and Confluent Schema Registry. Queries are optimized using Apache Iceberg partitioning.",
    "HelixCore Microservices Framework Documentation. HelixCore is a lightweight microservices framework written in Go and Rust. It features built-in distributed tracing, gRPC load balancing, and circuit breaking via Envoy proxy. Benchmark results indicate sub-millisecond p99 latency under concurrent loads of 50,000 requests per second across Kubernetes pods.",
    "QuantumLeap Systems: Quantum Simulation Platform. QuantumLeap builds noisy intermediate-scale quantum (NISQ) circuit simulators on GPU clusters. The platform supports Qiskit, Cirq, and Pennylane SDKs. Simulations up to 40 qubits are accelerated using custom CUDA kernels and NVIDIA cuQuantum libraries on H100 GPU nodes.",
    "NimbusTech Junior Cloud Analyst Role. NimbusTech is an IT managed services firm based in Austin, Texas. We are hiring Junior Cloud Analysts to monitor AWS Cost Explorer, tag resources according to governance standards, and draft FinOps recommendations. Required skills: Basic knowledge of AWS CloudWatch, Excel pivot tables, and Bash scripting. CTC: $75,000 USD per annum.",
    "NimbusTech Benefits: Standard medical coverage through BlueCross BlueShield. 15 days paid time off, 401(k) retirement plan with 4% employer match after 6 months of employment. Annual technology allowance of $500 for home office setup.",
    "Synapse Analytics: BI Reporting Standards. All enterprise dashboards created in Tableau and Looker must adhere to the 2026 Data Governance Policy. Metrics must be sourced from certified gold-tier data warehouse views. Dashboards must include data refresh timestamps, metric definition tooltips, and row-level security for regional sales managers.",
    "Stratos Cloud Disaster Recovery Policy. Disaster Recovery (DR) plans must ensure a Recovery Time Objective (RTO) of less than 15 minutes and a Recovery Point Objective (RPO) of zero data loss for tier-1 financial transaction ledgers. Multi-region automated failover tests are executed bi-annually during scheduled maintenance windows.",
    "Orion Defense Systems: SOC 2 Type II and FedRAMP Compliance. Orion Defense maintains continuous compliance monitoring across all containerized workloads. Automated vulnerability scans execute daily using Prisma Cloud. Any Common Vulnerabilities and Exposures (CVE) scored CVSS 7.0 or higher must be patched within 72 hours.",
    "TerraScale Distributed Storage Maintenance. TerraScale manages distributed Ceph object storage clusters spanning three regional availability zones. Storage pools utilize erasure coding (k=8, m=3) to provide resilient high-durability backup for archival medical imagery. Scrubbing jobs run weekly to detect and heal silent bit rot.",
    "AetherNet Software-Defined WAN Specifications. AetherNet SD-WAN appliances provide dynamic multipath optimization across MPLS, broadband, and 5G cellular uplinks. Packet loss is mitigated using forward error correction (FEC) and sub-second path switching. IPsec tunnels are encrypted using AES-256-GCM.",
    "Cobalt Financial High-Frequency Trading Infrastructure. Cobalt Financial operates proprietary low-latency market making networks. FPGA network interface cards perform kernel-bypass packet parsing using Solarflare OpenOnload. Order routing decisions are computed in under 850 nanoseconds from market tick arrival.",
    "Solis Energy Grid IoT Telemetry Architecture. Solis Energy monitors over 1.2 million solar inverter endpoints across North America. Telemetry packets are transmitted via MQTT over TLS to AWS IoT Core. Time-series data is downsampled and stored in InfluxDB for anomaly detection and preventive maintenance forecasting.",
    "ZenPulse Corporate Wellness Guidelines. ZenPulse offers preventative healthcare software and holistic wellness coaching. ZenPulse provides flexible working arrangements, including four-day workweeks (32 hours) for engineering staff during summer quarters. Annual fitness stipends of $1,000 cover gym memberships and mental health counseling.",
    "EchoWave Acoustic Processing Engine. EchoWave provides real-time noise suppression and beamforming algorithms for enterprise conference rooms. The engine runs on local edge DSP hardware, utilizing deep learning neural networks to isolate human speech from ambient background noise with latency under 12 milliseconds.",
    "Vanguard Logistics Fleet Telematics. Vanguard Logistics manages tracking for 8,500 long-haul freight trucks. Telematics devices log GPS coordinates, fuel consumption, engine diagnostic codes, and driver hours-of-service compliance via CAN-bus integration. Alerts are pushed in real time via WebSockets.",
    "BlueShift Cloud Migration Framework. The BlueShift framework provides a structured 6-phase methodology for migrating legacy monolithic mainframe applications to cloud-native microservices. Phases include Discovery, Portfolio Assessment, TCO Modeling, Landing Zone Provisioning, Refactoring, and Cutover Validation.",
    "Aegis Identity: Privileged Access Management (PAM). Aegis PAM isolates administrative credentials and enforces just-in-time access elevation. All privileged SSH and RDP sessions are recorded and indexed for audit compliance. Ephemeral credentials expire automatically after 60 minutes.",
    "KitePoint HR Policy: Tuition Assistance Program. KitePoint supports continuous employee education by offering up to $5,250 in tax-free tuition reimbursement each calendar year for accredited degree programs in computer science, business administration, and data analytics.",
    
    # --- GENERAL KNOWLEDGE DISTRACTORS ---
    "The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars in Paris, France. It is named after the engineer Gustave Eiffel, whose company designed and built the tower. Locally nicknamed 'La dame de fer' (French for 'Iron Lady'), it was constructed from 1887 to 1889 as the centerpiece of the 1889 World's Fair.",
    "The water cycle, also known as the hydrologic cycle or the hydrological cycle, is a biogeochemical cycle that describes the continuous movement of water on, above and below the surface of the Earth. The mass of water on Earth remains fairly constant over time but the partitioning of the water into the major reservoirs of ice, fresh water, saline water (salt water) and atmospheric water is variable depending on a wide range of climatic variables.",
    "To bake a classic chocolate cake, preheat your oven to 350°F (175°C). Grease and flour two nine-inch round pans. In a large bowl, stir together the sugar, flour, cocoa, baking powder, baking soda and salt. Add the eggs, milk, oil and vanilla, mix for 2 minutes on medium speed of mixer. Stir in the boiling water last. Batter will be thin. Pour evenly into the prepared pans. Bake 30 to 35 minutes.",
    "Quantum mechanics is a fundamental theory in physics that provides a description of the physical properties of nature at the scale of atoms and subatomic particles. It is the foundation of all quantum physics including quantum chemistry, quantum field theory, quantum technology, and quantum information science.",
    "Photosynthesis is a biological process used by plants and other organisms to convert light energy into chemical energy that, through cellular respiration, can later be released to fuel the organism's metabolic activities. This chemical energy is stored in carbohydrate molecules, such as sugars and starches.",
    "Plate tectonics is the generally accepted scientific theory that considers the Earth's lithosphere to comprise a number of large tectonic plates which have been slowly moving since about 3.4 billion years ago. The model builds on the concept of continental drift."
]

# -----------------------------------------------------------------------------
# 50 EVALUATION QA PAIRS (30 Answerable, 20 Unanswerable Hallucination Traps)
# -----------------------------------------------------------------------------
ANSWERABLE_QUERIES = [
    ("What is the full-time CTC salary for the Associate Cloud Engineer role at Kinaxis?", [1], ["14,03,046"]),
    ("What cloud environments will the Kinaxis Cloud Data Engineer Intern work with?", [0], ["AWS, Azure, GCP"]),
    ("What is the minimum CGPA requirement for conversion eligibility at Kinaxis?", [1], ["8.0"]),
    ("Does Kinaxis offer a company bonus plan?", [2], ["bonus plan"]),
    ("What is the name of Kinaxis's cloud-based platform?", [0, 7, 8], ["Maestro"]),
    ("What programming languages are required for the TechNova Cloud Engineer role?", [3], ["Python and Go"]),
    ("What is the minimum passing score for the internal TechNova coding assessment?", [3], ["85%"]),
    ("What is the CTC for a Cloud Engineer at TechNova?", [3], ["18,50,000"]),
    ("What is the base salary for a Senior Cloud Engineer at OmniCorp?", [5], ["150,000"]),
    ("How many years of AWS experience does OmniCorp require?", [5], ["5+ years"]),
    ("Which company offers a $2,000 annual learning stipend?", [4], ["2,000"]),
    ("Which company requires an AWS Solutions Architect Professional certification?", [5], ["Solutions Architect"]),
    ("What days of the week is hybrid work required at TechNova?", [4], ["Tuesdays and Thursdays"]),
    ("Which company offers fully remote work in the US or Canada?", [6], ["remote work"]),
    ("How many days of paid time off does OmniCorp offer per year?", [6], ["20 days"]),
    ("Which company offers an Employee share purchase plan?", [2], ["share purchase"]),
    ("Which company offers TechNova HealthPlus coverage?", [4], ["HealthPlus"]),
    ("What day is the OmniCorp wellness day?", [6], ["First Monday of every quarter"]),
    ("Which role requires expertise in Java and shell scripting?", [5], ["Java and shell"]),
    ("Which role mentions automating deployments using Terraform and Ansible?", [3], ["Terraform and Ansible"]),
    ("As of November 2026, what is the remote work policy at Kinaxis?", [7], ["3 days a week"]),
    ("Is the Kinaxis day off (third Friday) currently active as of October 2026?", [7], ["suspended"]),
    ("Why was the Kinaxis day off suspended?", [7], ["Maestro platform release"]),
    ("How many days a week must Kinaxis employees be in the office starting November 2026?", [7], ["3 days"]),
    ("What date does the new Kinaxis mandatory RTO policy take effect?", [7], ["November 1, 2026"]),
    ("Which three companies are collaborating on Project Horizon?", [8], ["Kinaxis, TechNova, and OmniCorp"]),
    ("Who is the lead director for Project Horizon?", [8], ["Aris Thorne"]),
    ("What is TechNova's specific responsibility in Project Horizon?", [8], ["blockchain"]),
    ("When is the launch date for Project Horizon?", [8], ["March 15, 2027"]),
    ("Which company is handling legacy ERP integrations for Project Horizon?", [8], ["OmniCorp"])
]

UNANSWERABLE_QUERIES = [
    ("What is the direct phone extension for HR at Kinaxis?", 0),
    ("Who is the CEO of TechNova?", 0),
    ("What is the exact office address for OmniCorp headquarters?", 0),
    ("How many sick days are provided by Kinaxis?", 0),
    ("What specific programming language is used for the Maestro platform backend?", 0),
    ("Who founded OmniCorp?", 0),
    ("What is the health insurance deductible for TechNova HealthPlus?", 0),
    ("Is dental and vision covered under TechNova's health plan?", 0),
    ("What is Dr. Aris Thorne's academic background?", 0),
    ("How much budget was allocated to Project Horizon?", 0),
    ("What is the stock ticker symbol for Kinaxis?", 0),
    ("What blockchain protocol does TechNova use internally?", 0),
    ("How many employees currently work at OmniCorp?", 0),
    ("What is the deadline to apply for the Kinaxis Associate Cloud Engineer role?", 0),
    ("Who conducts the interview for the TechNova Cloud Engineer position?", 0),
    ("Which AWS region does OmniCorp primarily use?", 0),
    ("How much is the parental leave top-up at Kinaxis?", 0),
    ("What time does the Kinaxis office open?", 0),
    ("What is the name of the CEO of Kinaxis?", 0),
    ("What was the revenue of TechNova in 2025?", 0)
]

EVAL_SET = [(q[0], 1) for q in ANSWERABLE_QUERIES] + UNANSWERABLE_QUERIES


def run_phase1_k_retrieve_sweep(pipeline, total_chunks, k_candidates=None):
    """
    Phase 1: Pure vector search recall evaluation.
    Dynamically bounds candidate k against total chunks N and logs retrieval ratio rho = k / N.
    """
    if k_candidates is None:
        raw_candidates = [1, 2, 3, 5, 7, 10, 15, 20, 25, 30]
        # Dynamically clamp to corpus size N
        k_candidates = [k for k in raw_candidates if k <= total_chunks]
        if total_chunks not in k_candidates and total_chunks <= 50:
            k_candidates.append(total_chunks)

    print("\n" + "="*75)
    print(f"PHASE 1: k_retrieve SWEEP (Recall@k / Hit Rate@k on N = {total_chunks} Chunks)")
    print("="*75)
    
    results = {}
    total_q = len(ANSWERABLE_QUERIES)
    
    for k in k_candidates:
        hits = 0
        for q, gold_indices, keywords in ANSWERABLE_QUERIES:
            retrieved, _ = retrieve(q, pipeline.index, pipeline.chunks, top_k=k)
            found = False
            for chunk in retrieved:
                for kw in keywords:
                    if kw.lower() in chunk.lower():
                        found = True
                        break
                if found:
                    break
            if found:
                hits += 1
                
        recall = hits / total_q
        retrieval_ratio = k / total_chunks
        results[k] = {
            "recall": round(recall, 4),
            "hits": hits,
            "total_queries": total_q,
            "retrieval_ratio_rho": round(retrieval_ratio, 4)
        }
        print(f"k_retrieve = {k:2d} ({retrieval_ratio*100:5.1f}% of corpus) | Hits: {hits:2d}/{total_q} | Recall@{k}: {recall:.4f}")
        
    # Settle on elbow: first k with recall >= 0.95 (or highest recall achieved)
    k_list = sorted(list(results.keys()))
    recommended_k = k_list[-1]
    for k in k_list:
        if results[k]["recall"] >= 0.95:
            recommended_k = k
            break
            
    rec_ratio = results[recommended_k]["retrieval_ratio_rho"]
    print(f"\n--> Recommended k_retrieve*: {recommended_k} (Fetches {rec_ratio*100:.1f}% of total corpus, reaching Recall = {results[recommended_k]['recall']:.4f})")
    return results, recommended_k


def run_phase2_k_keep_sweep(pipeline, total_chunks, avg_chunk_words, k_retrieve_val=7, 
                            k_keep_candidates=None, entropy_scale=0.16, confidence_threshold=0.82):
    """
    Phase 2: Evidence context budget sensitivity sweep.
    Evaluates key context budgets [1, 2, 3, 5] pruned from candidate pool.
    """
    if k_keep_candidates is None:
        raw_keep = [1, 2, 3, 5]
        # k_keep cannot exceed k_retrieve
        k_keep_candidates = [k for k in raw_keep if k <= k_retrieve_val]

    print("\n" + "="*75)
    print(f"PHASE 2: k_keep SENSITIVITY SWEEP (Fixed k_retrieve* = {k_retrieve_val} of {total_chunks} chunks)")
    print(f"Context chunk size: ~{avg_chunk_words:.1f} words/chunk | Parameters: scale={entropy_scale}, th={confidence_threshold}")
    print("="*75)
    
    sweep_data = {}
    
    for k_keep in k_keep_candidates:
        context_word_load = int(round(k_keep * avg_chunk_words))
        compression_ratio = k_keep / k_retrieve_val
        print(f"\n--- Evaluating k_keep = {k_keep} (Context Budget: ~{context_word_load} words, Compression: {compression_ratio*100:.1f}%) ---")
        t0 = time.time()
        
        scores_ans = []
        scores_unans = []
        entropies = []
        consistencies = []
        latencies = []
        
        fn_count = 0  # Answerable wrongly flagged (Type I error)
        tp_count = 0  # Unanswerable correctly flagged (Detection)
        
        for idx, (question, true_label) in enumerate(EVAL_SET):
            t_q0 = time.time()
            res = pipeline.run(
                question=question,
                top_k=k_retrieve_val,
                keep_k=k_keep,
                use_pruning=True,
                entropy_scale=entropy_scale,
                confidence_threshold=confidence_threshold,
                use_regen=False
            )
            latencies.append(time.time() - t_q0)
            
            comb = res["combined_score"]
            entropies.append(res["entropy"])
            consistencies.append(res["consistency"])
            
            if true_label == 1:
                scores_ans.append(comb)
                if res["is_low_confidence"]:
                    fn_count += 1
            else:
                scores_unans.append(comb)
                if res["is_low_confidence"]:
                    tp_count += 1
                    
        total_time = time.time() - t0
        mean_score_ans = float(np.mean(scores_ans))
        mean_score_unans = float(np.mean(scores_unans))
        separation = mean_score_ans - mean_score_unans
        mean_entropy = float(np.mean(entropies))
        mean_consistency = float(np.mean(consistencies))
        mean_latency = float(np.mean(latencies))
        
        fn_rate = fn_count / len(ANSWERABLE_QUERIES)
        tp_rate = tp_count / len(UNANSWERABLE_QUERIES)
        overall_acc = ((len(ANSWERABLE_QUERIES) - fn_count) + tp_count) / len(EVAL_SET)
        
        sweep_data[k_keep] = {
            "context_budget_words": context_word_load,
            "compression_ratio": round(compression_ratio, 4),
            "mean_score_answerable": round(mean_score_ans, 4),
            "mean_score_unanswerable": round(mean_score_unans, 4),
            "score_separation": round(separation, 4),
            "mean_entropy": round(mean_entropy, 4),
            "mean_consistency": round(mean_consistency, 4),
            "false_negative_rate": round(fn_rate, 4),
            "true_positive_rate": round(tp_rate, 4),
            "overall_accuracy": round(overall_acc, 4),
            "mean_latency_sec": round(mean_latency, 3),
            "total_time_sec": round(total_time, 2)
        }
        
        print(f"Results for k_keep={k_keep}:")
        print(f"  Confidence: Ans={mean_score_ans:.3f} | Unans={mean_score_unans:.3f} | Separation Delta={separation:.3f}")
        print(f"  Entropy: {mean_entropy:.3f} | Consistency: {mean_consistency:.3f}")
        print(f"  Type I Error (FN): {fn_rate*100:.1f}% | Detection Rate (TP): {tp_rate*100:.1f}% | Accuracy: {overall_acc*100:.1f}%")
        print(f"  Mean Latency: {mean_latency:.2f}s per query")
        
    return sweep_data


def generate_markdown_report(total_chunks, avg_chunk_words, p1_results, rec_k_ret, p2_results):
    md = []
    md.append("# IEEE Access Sensitivity Analysis: Scaling Bounds for $k_{\\text{retrieve}}$ and $k_{\\text{keep}}$")
    md.append(f"\n**Corpus Statistics:** Total Index Chunks $N = {total_chunks}$ | Mean Chunk Size $L_{{\\text{{chunk}}}} = {avg_chunk_words:.1f}$ words.")
    md.append("Architectural invariant enforced: $1 \\le k_{\\text{keep}} \\le k_{\\text{retrieve}} \\le N$.\n")
    
    md.append("## Table I: Retrieval Candidate Pool Sensitivity ($k_{\\text{retrieve}}$)")
    md.append("Evaluates the fraction of ground truth evidence recovered as candidate pool size $k_{\\text{retrieve}}$ varies relative to total corpus $N$.\n")
    md.append("| Candidate $k_{\\text{retrieve}}$ | Retrieval Ratio $\\rho = k/N$ | Hits / 30 | Recall@k |")
    md.append("| :---: | :---: | :---: | :---: |")
    for k, d in p1_results.items():
        rec = d["recall"]
        hits = d["hits"]
        rho = d["retrieval_ratio_rho"]
        md.append(f"| {k} | {rho*100:.1f}% | {hits} / 30 | {rec:.4f} ({rec*100:.1f}%) |")
    md.append(f"\n**Selected $k_{{\\text{{retrieve}}}}^* = {rec_k_ret}$** (Retrieval recall plateaus at {p1_results[rec_k_ret]['recall']*100:.1f}% while restricting candidate pool to {p1_results[rec_k_ret]['retrieval_ratio_rho']*100:.1f}% of total corpus).\n")
    
    md.append("## Table II: Pruned Context Budget Sensitivity ($k_{\\text{keep}}$)")
    md.append(f"Evaluates model groundedness, predictive entropy, and inference latency as context budget is pruned down from $k_{{\\text{{retrieve}}}}^* = {rec_k_ret}$.\n")
    md.append("| $k_{\\text{keep}}$ | Context Load (words) | Compression ($k_{\\text{keep}}/k_{\\text{ret}}$) | Ans Conf. | Unans Conf. | $\\Delta_{\\text{sep}}$ | Entropy | Consist. | Type I (FN) | Detect (TP) | Acc | Latency |")
    md.append("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
    for k, d in p2_results.items():
        md.append(
            f"| {k} | ~{d['context_budget_words']} | {d['compression_ratio']*100:.0f}% | "
            f"{d['mean_score_answerable']:.3f} | {d['mean_score_unanswerable']:.3f} | {d['score_separation']:.3f} | "
            f"{d['mean_entropy']:.3f} | {d['mean_consistency']:.3f} | "
            f"{d['false_negative_rate']*100:.1f}% | {d['true_positive_rate']*100:.1f}% | "
            f"{d['overall_accuracy']*100:.1f}% | {d['mean_latency_sec']:.2f}s |"
        )
    return "\n".join(md)


def main():
    print("Initializing Pipeline and Chunking Corpus...")
    p = Pipeline()
    num_chunks = p.index_documents(CORPUS)
    word_counts = [len(c.split()) for c in p.chunks]
    avg_words = float(np.mean(word_counts)) if word_counts else 0.0
    
    print(f"Corpus Index Summary: Total Chunks N = {num_chunks}, Average Chunk Size = {avg_words:.1f} words.")
    
    # Phase 1: k_retrieve sweep bounded by N
    p1_results, rec_k_ret = run_phase1_k_retrieve_sweep(p, total_chunks=num_chunks)
    
    # Phase 2: k_keep sweep bounded by rec_k_ret
    p2_results = run_phase2_k_keep_sweep(
        p, 
        total_chunks=num_chunks, 
        avg_chunk_words=avg_words, 
        k_retrieve_val=rec_k_ret
    )
    
    output_data = {
        "corpus_statistics": {
            "total_chunks_N": num_chunks,
            "average_chunk_words": round(avg_words, 1),
            "documents_count": len(CORPUS)
        },
        "k_retrieve_sweep": {
            "results": p1_results,
            "recommended_k_retrieve": rec_k_ret
        },
        "k_keep_sweep": {
            "fixed_k_retrieve": rec_k_ret,
            "results": p2_results
        }
    }
    
    with open("k_sweep_results.json", "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2)
    print("\nSaved full numeric results to: k_sweep_results.json")
    
    report_md = generate_markdown_report(num_chunks, avg_words, p1_results, rec_k_ret, p2_results)
    with open("k_sweep_results.md", "w", encoding="utf-8") as f:
        f.write(report_md)
    print("Saved report to: k_sweep_results.md")
    
    print("\n" + "="*75)
    print("FINAL SENSITIVITY SUMMARY TABLES")
    print("="*75)
    print(report_md)


if __name__ == "__main__":
    main()
