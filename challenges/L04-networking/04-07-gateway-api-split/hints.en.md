## Hint 1
Gateway API replaces Ingress with more expressive resources.
## Hint 2
An `HTTPRoute` with `parentRefs` to the Gateway and several `backendRefs`.
## Hint 3
Each `backendRef` accepts `weight`: 80 and 20.
