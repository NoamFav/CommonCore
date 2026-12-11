<div align="center">

<h1>42 Common Core</h1>

<p><strong>All my projects from the 42 Common Core, in one place.</strong></p>

</div>

Most Common Core projects are small, self-contained exercises: they live
directly in this repository, one folder each. The few that grow into something
worth maintaining on their own (a library I keep using, a full game, a team
project) get their **own repository** and are linked here as git submodules.

## Getting started

```sh
git clone --recurse-submodules https://github.com/NoamFav/42-CommonCore.git
```

Already cloned without submodules:

```sh
git submodule update --init --recursive
```

## Projects

| Area | Project | Language | Home | Status |
| --- | --- | --- | --- | --- |
| Programming fundamentals | [libnf](ProgFund/Libnf) (libft, ft_printf, get_next_line) | C | [own repo](https://github.com/NoamFav/libnf) | done |
| Programming fundamentals | [push_swap](ProgFund/Push_Swap) | C | here | done |
| Algorithmics | [Fly-in](Algorithmics/FlyIn) | Python | here | not started |
| OOP | [Python Piscine](OOP/PythonPiscine) | Python | here | done |
| OOP | [A-Maze-ing](OOP/A_maze_ing) | Python | here | not started |
| OOP | [Pac-Man](OOP/Pacman) | Python | own repo | not started |
| System & network | [Born2beRoot](SysNet/Born2beRoot) | Debian, Bash | here | in progress |
| System & network | [NetPractice](SysNet/Net_Practice) | networking | here | not started |
| System & network | [Inception](SysNet/Inception) | Docker | here | not started |
| System & network programming | [Codexion](SysNetProg/Codexion) | C | here | not started |
| System & network programming | [The Answer Protocol](SysNetProg/TheAnswerProtocol) | TBD | own repo | not started |
| AI | [call me maybe](AI/call_me_maybe) | Python | here | not started |
| AI | [RAG Against the Machine](AI/RAG) | Python | here | not started |
| AI | [Agent Smith](AI/AgentSmith) | Python | own repo | not started |
| Web | [ft_transcendence](WebProg/Ft_transcendance) | TBD | own repo | not started |

`Algorithmics/Push_Swap` is a symlink to `ProgFund/Push_Swap`: the project
counts toward both areas.

## Layout

```
42-CommonCore/
├── ProgFund/        programming fundamentals
├── Algorithmics/
├── OOP/
├── SysNet/          system administration and networking
├── SysNetProg/      system and network programming
├── AI/
└── WebProg/
```

## What gets its own repository

A project moves out to its own repository, linked back here as a submodule,
when at least one of these holds:

- **I keep using it** after the evaluation (libnf).
- **It is a full application**, big enough to stand on its own as a portfolio
  piece (Pac-Man, ft_transcendence).
- **It is a team project**, so teammates need a repository they can push to
  without access to all of my work (Pac-Man, The Answer Protocol, Agent Smith,
  ft_transcendence).

Everything else stays here. A project that outgrows this repository later can
be split out with its history intact:

```sh
git subtree split --prefix=AI/RAG -b rag
```

## History

`OOP/PythonPiscine` and `ProgFund/Push_Swap` used to be separate repositories
(`NoamFav/OOP` and `NoamFav/Push_Swap`). Their full commit history was imported
here under their current paths, so `git log -- ProgFund/Push_Swap` shows it.
The old standalone `Printf` and `GetNextLine` repositories were folded into
libnf.
