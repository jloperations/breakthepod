# BreakThePod

[Español](README.md)

Kubernetes challenges to solve on your Mac or on Windows. `btp start` leaves you a problem set up in a local
cluster, you solve it with `kubectl` or `docker`, and `btp check` tells you if it is right.

There are 40 challenges: containers, architecture, workloads, configuration and networking. In 11 of
them something is broken and you have to find out what.

Heads up: I have not tested the installation on a clean Mac yet. If it fails, open an issue.

## Coming from k8slab

Same project, new name; the command is now `btp`. Your progress is copied over the first time. Before
installing, delete the old cluster, which uses the same port:

```bash
kind delete cluster --name k8slab; docker rm -f k8slab-registry
```

## Installation on Mac

You need an Apple Silicon Mac, 8 GB of RAM (16 is better) and about 20 GB free.

```bash
git clone https://github.com/jloperations/breakthepod-free.git
cd breakthepod-free
./install.sh --check   # shows what is missing, changes nothing
./install.sh
source .venv/bin/activate
btp lang en
```

The installer messages are in Spanish only.

Before running it, know what it does: it installs anything missing with Homebrew (OrbStack, kind,
kubectl, helm, cilium-cli, kubeseal and Python), creates a 4-node `btp` cluster and a registry
at `localhost:5001`, and points your `kubectl` to `kind-btp`. Progress is stored in
`~/.btp`. OrbStack has its own license, check it if this is a work machine.

## Installation on Windows

It runs on WSL2 (Linux inside Windows). It is tested automatically on Windows Server 2025 with WSL2,
**not on a Windows 10 or 11 PC**: if it fails, open an issue.

You need Windows 10 2004 or later (or Windows 11), virtualization enabled in the BIOS, 16 GB of RAM
recommended and about 20 GB free. In PowerShell, as Administrator the first time:

```powershell
iwr https://raw.githubusercontent.com/jloperations/breakthepod-free/main/install.ps1 -OutFile install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

It installs WSL2 with Ubuntu 24.04 if you don't have it (it may ask you to reboot and create a user;
then run it again), clones the repo inside and installs Docker, kind, kubectl, helm and kubeseal. If
you already use Docker Desktop with WSL integration enabled, that one is used. `-Check` only
diagnoses.

Everything is used from the **Ubuntu** terminal, not from PowerShell:

```bash
source ~/breakthepod-free/.venv/bin/activate
btp lang en
btp list
```

If you close every Ubuntu terminal, Windows shuts WSL down and the cluster stops. When you come back,
run `btp resume`.

Your work files live inside Ubuntu (`~/.btp/work`); `explorer.exe .` opens the current folder in
Windows. If you already have WSL with Ubuntu 24.04, or run Ubuntu directly, just clone the repo in
your home folder and run `./install.sh`.

With less than 16 GB, WSL may run short: create `%UserProfile%\.wslconfig` with this and run
`wsl --shutdown`.

```ini
[wsl2]
memory=8GB
```

## Usage

```bash
btp list
btp start 00-01
btp check
```

If you get stuck, `btp hint` gives a hint (costs 5 XP) and `btp hint-ai` asks you questions
about what it sees in the cluster (fixed rules, there is no model behind it). With
`btp solution --force` you see the solution.

There is also `show` (re-read the task), `restart` (start the challenge over, your work on it is
lost), `reset`, `pause`, `resume`, `status`, `badges`, `review <path>` to review your manifests and
`ui`, a web dashboard at http://localhost:9095. `btp --help` explains them.

Each level opens once you complete 6 of the 8 challenges of the previous one.

## Language

`btp lang en` switches challenges, CLI and dashboard to English; `btp lang es` goes back to
Spanish. The dashboard also has a selector.

## What it is not

It is not a course or an exam simulator. It helps you practise part of what CKA, CKAD and CKS
cover, but not all of it, and it is not official material. There are no challenges on storage,
scheduling, scaling, observability or GitOps. On Windows it only works inside WSL2, and I have not
tested it on Intel Macs.

## If something goes wrong

The check says something does not exist but you can see it: you almost certainly created it in
another cluster.

```bash
kubectl config use-context kind-btp
```

`command not found: btp`: you need `source .venv/bin/activate`.

Docker does not respond: on Mac, open OrbStack; on Ubuntu/WSL, `sudo systemctl start docker`.

`bad interpreter` or `\r` errors on Windows: you cloned the repo from Windows. Clone it inside Ubuntu.

Pods `Pending` for no reason: you ran out of memory. Clean old challenges with
`btp reset <id>` or give OrbStack more memory.

To start with a fresh cluster, `make down` and `make up`.

## Uninstall

```bash
btp reset --all
make down
rm -rf ~/.btp   # this deletes your progress
```

What was installed with Homebrew (or in Ubuntu) stays.

## License

Free for learning on your own. It is not open source: it cannot be redistributed, sold or used in
courses or companies without permission. Details (in Spanish) in [LICENSE](LICENSE).

Not affiliated with the CNCF, the Linux Foundation or the projects it uses.
