## Hint 1
Does the final binary need the compiler?
## Hint 2
Two `FROM`: compile in the first, copy with `COPY --from=` into a minimal base (`scratch`/distroless).
## Hint 3
Compile with `CGO_ENABLED=0` for a static binary and use it in `FROM scratch`.
