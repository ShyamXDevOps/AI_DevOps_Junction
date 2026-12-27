## CrashLoopBackOff
Check `kubectl logs <pod> --previous` and `kubectl describe pod <pod>`. Common causes are missing environment variables, bad entrypoint commands, or failing liveness probes.

## OOMKilled (Exit Code 137)
Exit code 137 usually means the container exceeded its cgroup memory limit. Inspect memory metrics, compare requests/limits, and profile for memory leaks before raising limits.

## ImagePullBackOff
Verify image name/tag, registry reachability, and `imagePullSecrets` attached to the pod's ServiceAccount.
