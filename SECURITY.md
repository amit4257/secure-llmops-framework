
# Security Policy
## Project Overview
Secure LLMOps Framework is an academic project demonstrating
secure deployment, monitoring, versioning, and governance
of Large Language Models on Kubernetes.
## Supported Version
The current development version on the `main` branch
is supported for security improvements.
## LLM-Specific Security Checks
The project focuses on the following security areas:
1. **Prompt Injection**
   - Identify potentially malicious prompts attempting
     to override model instructions.
   - Evaluate model responses for unsafe behavior.
2. **Model Integrity**
   - Track the LLM model name and version.
   - Verify that the expected model is deployed.
3. **Inference API Security**
   - Validate API inputs.
   - Reject empty or invalid prompts.
   - Avoid exposing sensitive information in responses.
4. **Container Security**
   - Scan container images using Trivy.
   - Identify HIGH and CRITICAL vulnerabilities.
   - Apply Kubernetes security controls.
5. **Resource Protection**
   - Monitor CPU and memory consumption.
   - Apply Kubernetes resource limits.
   - Observe inference latency and token throughput.
## Reporting Security Issues
Please report potential security issues privately
to the repository maintainer through GitHub.
Do not publicly disclose vulnerabilities before
they have been reviewed.
## Project Scope
This is an academic prototype running on Minikube.
Security checks are intended for demonstration and
evaluation purposes and do not guarantee production-level
security.
