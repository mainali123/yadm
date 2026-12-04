# Dotfiles

Personal dotfiles, managed with [yadm](https://yadm.io).

## Contents

Click a tool to expand its notes.

<details>
<summary><h2>Tmux</h2></summary>

Config: [`~/.config/tmux/tmux.conf`](.config/tmux/tmux.conf) · Plugins via [tpm](https://github.com/tmux-plugins/tpm) (`tmux-sensible`) · Shell: fish

### The prefix

Every shortcut below starts with the **prefix: `Ctrl+a`**. Press `Ctrl+a`, release, then press the key.
So `Ctrl+a` `v` means: press Ctrl+a, let go, press v.

Keys marked 🔁 are **repeatable**: press the prefix once, then tap the key several times (within ~0.5s).

### Sessions

Run these in your shell, outside tmux:

| Command | What it does |
|---|---|
| `tmux` | Start a new session |
| `tmux new -s work` | Start a new session named `work` |
| `tmux ls` | List sessions |
| `tmux a` | Attach to the last session |
| `tmux a -t work` | Attach to the session `work` |
| `tmux kill-session -t work` | Kill the session `work` |

Inside tmux:

| Keys | What it does |
|---|---|
| `Ctrl+a` `d` | Detach (session keeps running in the background) |
| `Ctrl+a` `s` | Pick a session from a list |
| `Ctrl+a` `(` / `)` | Previous / next session |
| `Ctrl+a` `$` | Rename the current session |

### Windows (tabs)

| Keys | What it does |
|---|---|
| `Ctrl+a` `c` | New window |
| `Ctrl+a` `,` | Rename the current window |
| `Ctrl+a` `0`…`9` | Go to window number N |
| `Ctrl+a` `n` / `p` | Next / previous window |
| `Ctrl+a` `Ctrl+n` / `Ctrl+p` | Next / previous window (keep Ctrl held) |
| `Ctrl+a` `b` | Previous window *(custom)* |
| `Ctrl+a` `a` | Jump back to the last window you used |
| `Ctrl+a` `w` | Pick a window from a tree of all sessions and windows |
| `Ctrl+a` `f` | Find a window by name or text |
| `Ctrl+a` `&` | Kill the current window (asks first) |

### Panes (splits)

| Keys | What it does |
|---|---|
| `Ctrl+a` `v` | Split left / right, in the **current folder** *(custom)* |
| `Ctrl+a` `r` | Split top / bottom, in the **current folder** *(custom)* |
| `Ctrl+a` `h` `j` `k` `l` 🔁 | Move to the pane left / down / up / right *(custom)* |
| `Ctrl+a` `H` `J` `K` `L` 🔁 | Resize the pane left / down / up / right by 5 *(custom)* |
| `Ctrl+a` `z` | Zoom: make the pane full screen, press again to restore |
| `Ctrl+a` `o` | Go to the next pane |
| `Ctrl+a` `q` | Show pane numbers; press a number to jump to that pane |
| `Ctrl+a` `{` / `}` | Swap the pane with the previous / next one |
| `Ctrl+a` `Space` | Cycle through layouts (side by side, stacked, grid…) |
| `Ctrl+a` `!` | Move the pane into its own new window |
| `Ctrl+a` `x` | Kill the current pane (asks first) |

The mouse also works: click a pane to focus it, drag a border to resize, scroll to see history.

### Copy mode (scroll, search, copy)

Vi keys are on.

| Keys | What it does |
|---|---|
| `Ctrl+a` `[` | Enter copy mode (or just scroll up with the mouse) |
| `h` `j` `k` `l`, `w` `b`, `Ctrl+u` / `Ctrl+d` | Move around, like vim |
| `g` / `G` | Jump to the top / bottom of the history |
| `/` / `?` | Search down / up |
| `n` / `N` | Next / previous match |
| `Space` | Start a selection |
| `V` | Select whole lines |
| `v` | Switch to block (rectangle) selection |
| `Enter` | Copy the selection and leave copy mode |
| `q` | Leave copy mode |
| `Ctrl+a` `]` | Paste what you copied |

Dragging with the mouse selects and copies too.

### Config and help

| Keys | What it does |
|---|---|
| `Ctrl+a` `R` | Reload `tmux.conf` (shows "tmux.conf reloaded") *(custom)* |
| `Ctrl+a` `:` | Open the tmux command prompt (e.g. `:kill-server`) |
| `Ctrl+a` `?` | List every key binding |
| `Ctrl+a` `e` | Edit the fish command you're typing in nvim *(custom)* |
| `Ctrl+a` `t` | Show a big clock (any key to exit) |
| `Ctrl+a` `Ctrl+a` | Send a real `Ctrl+a` to the program (e.g. go to start of line in the shell) |

### Plugins (tpm)

| Keys | What it does |
|---|---|
| `Ctrl+a` `I` | Install plugins listed in `tmux.conf` |
| `Ctrl+a` `U` | Update plugins |
| `Ctrl+a` `Alt+u` | Remove plugins no longer listed |

### Everyday workflow

1. `tmux new -s project`, one session per project.
2. `Ctrl+a` `v` to open a side pane in the same folder (editor on the left, shell on the right).
3. `Ctrl+a` `z` to zoom into a pane when you need focus, `Ctrl+a` `z` again to come back.
4. `Ctrl+a` `c` for a new window for logs or a server; `Ctrl+a` `a` to flip between the two you use most.
5. `Ctrl+a` `d` to leave; everything keeps running. `tmux a` to come back.

</details>
