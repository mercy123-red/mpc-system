# Security Test Report

## Test Scope

The security test covers the source code of the MPC system, including cryptographic modules, client-server communication modules, graphical user interface modules, and supporting scripts.

Generated directories and local environment files are excluded from the test scope, including build, dist, __pycache__, .idea, .venv, and venv.

## Static Security Scan

The project uses Bandit to perform static security analysis on Python source files.

```bash
bandit -r . -x .venv,venv,build,dist,__pycache__,.idea
```

## Dangerous Keyword Scan

The project provides a lightweight keyword scan script to detect risky patterns such as eval, exec, os.system, subprocess, and pickle.

```bash
python tools/security_keyword_scan.py
```

## Manual Review

The project source code was manually reviewed for suspicious backdoor behavior, hidden command execution, unauthorized command installation, credential leakage, and malicious payload execution.

## Result

No intentional backdoor or malicious code was found in the reviewed source code. The original unsafe eval usage and runtime pip installation logic have been replaced with safer implementation.
