## Hint 1
`kubectl describe pod`: look at `Last State` and `Reason`.
## Hint 2
`OOMKilled` (137): the container exceeded its memory limit.
## Hint 3
`kubectl set resources deploy hungry -n c0208 --limits=memory=256Mi`
