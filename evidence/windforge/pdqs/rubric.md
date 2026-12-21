# Windforge Expedition Full-Landing PDQS / AD-VQA Rubric (Blueprint Thresholds)

> Claim scope: `TEST_ENV_ONLY_LOCAL_RENDER_AND_RUNTIME`; not formal qualification, host attestation or human preference.

- Weights: Q01=8 Q02=10 Q03=16 Q04=12 Q05=8 Q06=14 Q07=7 Q08=7 Q09=6 Q10=7 Q11=2 Q12=3.
- Required blueprint gates: weighted >=85; every applied domain >=75; Q02/Q03/Q04/Q06 >=80; all 15 HG PASS.
- No local threshold downgrade is allowed; thresholds are frozen at 85/75/80.
- Q11.1-Q11.5: preregistered owner-ruling N/A for local scope; no Steam/store submission claim.
- HG02 local scope: real input events traverse AgentKit loopback TCP -> Input.parse_input_event -> InputEventKey; physical_input_used=false is REQUIRED by the background-only policy, not a failure.
- Every PASS must bind the current `subject_digest` / `build_digest` and an executed command/stdout/exit/raw file.
- Two fresh, distinct local review arms, each binding the exact subject/build digest; conservative minimum per domain; no maker self-review.
