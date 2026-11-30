---

title: "Work Experience"
excerpt: "Work Experience"
author_profile: true
permalink: /work-experience/
--- 

{% include base_path %}

Research Intern
:   *National Institute of Advanced Industrial Science and Technology (AIST)*
:   May 2026 - Aug 2026
:   Tokyo, Japan
    - Designed an agentic benchmarking platform in which each run executes inside a **Docker** sandbox, letting the agent provision its own test environment and run benchmarks there; targets multi-step reasoning and tool-use tasks

Graduate Research Assistant, APEX Lab
:   *University of Minnesota, Twin Cities* (advisor: Prof. [Caiwen Ding](https://caiwending.github.io))
:   Sep 2025 - Present
:   Minneapolis, Minnesota
    - Developing multi-agent LLM frameworks (Planner, Coder, Verifier) for end-to-end **GPU/CUDA** program generation, trained with rubric-based agentic **reinforcement learning** in **verl** with **vLLM** rollouts; near-100% success on KernelBench end-to-end tasks and a 1.72x speedup over the multi-agent baseline ([StitchCUDA](https://arxiv.org/abs/2603.02637), ICML 2026; [CUDAHercules](https://arxiv.org/abs/2605.08467) benchmark)
    - Built dialogue-based synthetic data generation pipelines for LLM code translation (Fortran to C++, C++ to CUDA) with compiler and runtime feedback; fine-tuning raised unit-test pass rates by over 56% on C++ to CUDA ([Beyond Code Pairs](https://arxiv.org/abs/2512.03086), ACL 2026)
    - Lead author of **Lumi Agent**, an autonomous LLM agent that plans and runs Lumerical FDTD simulations for photonic waveguide experiments ([GLSVLSI 2026](https://dl.acm.org/doi/abs/10.1145/3787109.3816402))
    - Lead author of **QFoldAgent**, a multi-agent system that applies quantum optimization to protein structure prediction ([arXiv 2026](https://arxiv.org/abs/2607.22549))
    - Contributed to **InfantAgent-Next**, a multimodal generalist agent for automated computer interaction ([NeurIPS 2025](https://arxiv.org/abs/2505.10887))

Software Engineer 
:   *[Tricia 42 LLC](https://heytricia.ai/)* 
:   May 2024 - Nov 2024 
:   Remote 
    - Led 3 developers building the **Next.js** chat interface for the Tricia platform
    - Implemented RAG with Supabase and a vector database, using the **Vercel AI SDK** for chat

Software Engineer 
:   *InfoIMAGE, Inc.*
:   Mar 2024 - Apr 2025
:   Brisbane, California
    - Led a team of four designing and building an internal website
    - Built an internal Core platform with **Next.js** and **Flask**, making data sample lookup **80%** faster
    - Designed a **SQLAlchemy** ORM and **RESTful APIs**, improving data consistency by 50%
    - Automated a Python data-parsing pipeline, cutting manual mapping by 50%

Machine Learning Engineer
:   *Amazon Alexa Prize / University of California, Santa Cruz*
:   Sep 2022 - Sep 2023 
:   Santa Cruz, California
    - Fine-tuned RedPajama 3B with **LoRA** on **AWS SageMaker**, cutting training time 23% and raising user ratings 30%
    - Deployed an auto-scaling inference server on **AWS EC2**, making the system 34% faster
    - Improved user satisfaction 13.5% through **A/B testing** of dialog managers

Data Scientist Intern
:   *[HPC-FAIR](https://hpc-fair.github.io/team.html) / Lawrence Livermore National Laboratory*
:   Jun 2022 - Sep 2022 
:   Livermore, California
    - Fine-tuned **CodeBERT** on DataRaceBench for parallel C/C++ code, with 10% faster training by freezing layers
    - Built a **Scrapy** pipeline that collected data 25% faster for SARS-CoV-2 inhibitor analysis


Research Assistant, ERIC Lab
:   *University of California, Santa Cruz* (advisor: Prof. [Xin Eric Wang](https://eric-xw.github.io/))
:   Aug 2021 - Jun 2023
:   Santa Cruz, California
    - Collected vision-and-dialog navigation data by simulating drone controllers for the Aerial Vision-and-Dialog Navigation (AVDN) dataset ([Findings of ACL 2023](https://aclanthology.org/2023.findings-acl.190/))
