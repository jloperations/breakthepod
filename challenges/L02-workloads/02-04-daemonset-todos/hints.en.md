## Hint 1
Why does a plain DaemonSet not reach the control-plane?
## Hint 2
The control-plane node has a *taint*.
## Hint 3
Add a toleration `operator: Exists` with `effect: NoSchedule` to the pod template.
