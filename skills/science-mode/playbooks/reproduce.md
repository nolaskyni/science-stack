# Reproduce a result

1. Identify the source version and one panel, number, or behavior. Use
   `reproduce-results` to establish what would count as agreement before
   examining the rerun.
2. Compare the source protocol with the available code and inputs. Use
   `experimental-task-fidelity` for disputed task behavior. Resolve scientific
   departures with the researcher.
3. For a comparison alone, inspect the existing artifacts without running code.
   For an authorized rerun, work in a separate output location. Start with a
   known input. Preserve the reference and rerun artifacts, including
   discrepancies. Record versions, seeds, and commands.
4. Compare intermediate quantities in order. Report the first divergence. Only
   if diagnostic runs are in scope, vary one suspected cause and report how the
   discrepancy changed. Stop at the agreed limit.

If the original inputs are unavailable, describe exactly what the substitute
checks. Leave the original result unverified.
