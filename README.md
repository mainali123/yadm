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

<details>
<summary><h2>Neovim</h2></summary>

Config: [`~/.config/nvim`](.config/nvim) · [LazyVim](https://www.lazyvim.org) · Neovim 0.12

**Leader = `Space`.** `Space` `f` `f` means: press Space, then f, then f.
Press `Space` and **wait**: a menu (which-key) shows every next key. `Space` `s` `k` searches all keymaps by name.

⭐ = must-use, learn these first. *(custom)* = set in this config, not a LazyVim default.

<details>
<summary><b>📂 Finding files and projects</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `Space` | Find files (project root); same as `Space` `f` `f` |
| `Space` `f` `F` | Find files (current folder) |
| `Space` `f` `g` | Find git-tracked files |
| ⭐ `Space` `f` `r` | Recent files |
| `Space` `f` `R` | Recent files (current folder) |
| `Space` `f` `c` | Find a nvim config file |
| `Space` `f` `p` | Switch project |
| `Space` `f` `n` | New file |
| ⭐ `Space` `e` | File explorer (project root); same as `Space` `f` `e` |
| `Space` `E` | File explorer (current folder); same as `Space` `f` `E` |
| `g` `x` | Open the file path or URL under the cursor |

**Inside a picker:** type to filter · `Ctrl+j` / `Ctrl+k` move · `Enter` open · `Ctrl+v` / `Ctrl+s` open in a vertical / horizontal split · `Esc` close.
**Inside the explorer:** `a` add (end with `/` for a folder) · `d` delete · `r` rename · `c` copy · `m` move · `H` hidden files · `?` help.

</details>

<details>
<summary><b>🔍 Searching text and replacing</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `/` | Search text in the project (live grep); same as `Space` `s` `g` |
| `Space` `s` `G` | Search text in the current folder |
| ⭐ `Space` `s` `w` | Search the word under the cursor, or the selection (project) |
| `Space` `s` `W` | Same, current folder |
| ⭐ `Space` `s` `b` | Search lines in this file |
| `Space` `s` `B` | Search in all open files |
| ⭐ `Space` `s` `r` | Search and replace across the project (also on a selection) |
| `Space` `s` `R` | Reopen the last picker where you left off |
| `/` / `?` | Search forward / backward in the file |
| `*` / `#` | Search the word under the cursor forward / backward |
| `n` / `N` | Next / previous match |
| `Esc` | Clear the search highlight |
| `Space` `s` `/` | Search history |
| `Space` `s` `c` / `Space` `:` | Command history |
| `Space` `s` `C` | Run a command from a list |

</details>

<details>
<summary><b>🏃 Moving around a file</b></summary>

| Keys | Action |
|---|---|
| ⭐ `s` + letters | **Flash**: type where you want to go, then the label letter |
| ⭐ `Ctrl+o` / `Ctrl+i` | Jump back / forward through where you've been |
| `Space` `s` `j` | Jump list picker |
| ⭐ `Ctrl+d` / `Ctrl+u` | Half a page down / up |
| `Ctrl+f` / `Ctrl+b` | Full page down / up |
| `gg` / `G` | Top / bottom of the file |
| `%` | Matching bracket |
| `]` `t` / `[` `t` | Next / previous TODO comment |
| `]` `]` / `[` `[` (or `Alt+n` / `Alt+p`) | Next / previous use of the word under the cursor |
| `m` + letter, then `'` + letter | Set a mark / jump back to it |
| `Space` `s` `m` | Marks picker |
| `Space` `c` `s` | Outline of the file's symbols (Aerial) |
| `Space` `s` `s` | Jump to a symbol in this file |
| `Space` `s` `S` | Jump to a symbol anywhere in the project |

</details>

<details>
<summary><b>🎯 Selecting text (text objects)</b></summary>

Combine an action (`v` select, `d` delete, `c` change, `y` copy) with `a` (around) or `i` (inside) and an object.

| Keys | Action |
|---|---|
| ⭐ `a` / `i` + `f` | Function, e.g. `vaf` select function, `dif` empty the body |
| `a` / `i` + `c` | Class |
| ⭐ `a` / `i` + `a` | Argument, e.g. `cia` change one argument |
| ⭐ `a` / `i` + `q` | Any quote, e.g. `ciq` change the string |
| `a` / `i` + `b` | Any bracket `()` `[]` `{}` |
| `a` / `i` + `t` | HTML / XML tag |
| `a` / `i` + `o` | Block (if / loop / etc.) |
| `a` / `i` + `u` | Function call |
| `a` / `i` + `d` / `e` / `g` | Digits / word part (camelCase) / whole file |
| `a` / `i` + `n` / `l` + object | **Next / last** object, e.g. `cinq` changes inside the next quote |
| `g` `[` / `g` `]` | Move to the start / end of the "around" object |
| `i` `h` | Inside a git hunk, e.g. `vih` |
| ⭐ `Ctrl+Space` | Select the syntax node; press again to grow |
| `S` | Flash Treesitter: pick a node to select by label |
| `]` `n` / `[` `n` | (visual) Next / previous node |
| `]` `N` / `[` `N` | (visual) Next / previous sibling node |
| `r` (after `y` / `d` / `c`) | Remote Flash: e.g. `yr` + jump + motion copies from elsewhere without moving |
| `R` (visual / after an operator) | Treesitter search |

</details>

<details>
<summary><b>✏️ Editing text</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Ctrl+s` | Save (any mode) |
| ⭐ `Ctrl+z` / `Ctrl+r` | Undo / redo, works in insert mode too *(custom)* |
| ⭐ `Space` `U` | Undo tree: every past version of the file *(custom)* |
| `Space` `s` `u` | Undo history picker |
| ⭐ `g` `c` `c` | Comment / uncomment the line |
| `g` `c` + motion | Comment a range (`gcip`); `gc` in visual mode |
| `g` `c` `o` / `g` `c` `O` | Add a comment below / above |
| ⭐ `Alt+j` / `Alt+k` | Move the line or selection down / up |
| `Ctrl+Shift+↓` / `Ctrl+Shift+↑` | Move the line or selection *(custom)* |
| ⭐ `g` `s` `a` + motion + char | Add surrounding: `gsaiw"` wraps the word in quotes |
| ⭐ `g` `s` `d` + char | Delete surrounding: `gsd"` |
| ⭐ `g` `s` `r` + old + new | Replace surrounding: `gsr"'` |
| `g` `s` `f` / `g` `s` `F` / `g` `s` `h` | Find right / find left / highlight the surrounding |
| `]` `Space` / `[` `Space` | Add an empty line below / above |
| `.` | Repeat the last change |
| `Space` `s` `"` | Registers (everything you've copied) |
| `Ctrl+Backspace` | (insert) Delete the previous word *(custom)* |
| `Ctrl+w` / `Ctrl+u` | (insert) Delete the word / line before the cursor |
| `( [ { " ' `` ` `` | Auto-closing pairs; toggle with `Space` `u` `p` |

</details>

<details>
<summary><b>🧠 Code intelligence (LSP)</b></summary>

| Keys | Action |
|---|---|
| ⭐ `g` `d` | Go to definition |
| ⭐ `g` `r` | References |
| `g` `D` | Go to declaration |
| `g` `I` | Go to implementation |
| `g` `y` | Go to type definition |
| `g` `a` `i` / `g` `a` `o` | Who calls this / what this calls |
| ⭐ `K` | Documentation for what's under the cursor |
| `g` `K` / `Ctrl+k` (insert) | Signature help (function parameters) |
| ⭐ `Space` `c` `a` | Code action: quick fixes, imports (also on a selection) |
| `Space` `c` `A` | Source action |
| ⭐ `Space` `c` `r` | Rename a symbol everywhere |
| `Space` `c` `o` | Organize imports |
| ⭐ `Space` `c` `f` | Format the file or selection |
| `Space` `c` `F` | Format injected languages (e.g. SQL inside Python) |
| `Space` `c` `S` | References / definitions in a Trouble panel |
| `Space` `c` `v` | Pick the Python virtualenv |
| `Space` `c` `l` | LSP info |
| `Space` `c` `m` | Mason: install language servers, linters and formatters |
| `gra` `grn` `grr` `gri` `grt` `gO` | Neovim built-in versions: action, rename, refs, impl, type, symbols |

</details>

<details>
<summary><b>🚨 Errors, warnings and TODOs</b></summary>

| Keys | Action |
|---|---|
| ⭐ `]` `d` / `[` `d` | Next / previous diagnostic |
| ⭐ `]` `e` / `[` `e` | Next / previous error only |
| `]` `w` / `[` `w` | Next / previous warning only |
| `]` `D` / `[` `D` | Last / first diagnostic in the file |
| ⭐ `Space` `c` `d` | Full message for this line |
| `Ctrl+w` `d` | Diagnostic under the cursor in a float |
| ⭐ `Space` `x` `x` | All diagnostics in a list (Trouble) |
| `Space` `x` `X` | This file's diagnostics (Trouble) |
| `Space` `s` `d` / `Space` `s` `D` | Diagnostics picker (project / file) |
| `Space` `s` `t` / `Space` `s` `T` | TODO picker (all / TODO+FIX+FIXME only) |
| `Space` `x` `t` / `Space` `x` `T` | TODOs in Trouble |
| `Space` `x` `q` / `Space` `x` `Q` | Quickfix list (plain / Trouble) |
| `Space` `x` `l` / `Space` `x` `L` | Location list (plain / Trouble) |
| `]` `q` / `[` `q` | Next / previous quickfix or Trouble item |
| `]` `Q` / `[` `Q` | Last / first quickfix item |
| `]` `l` / `[` `l` | Next / previous location-list item |
| `Space` `s` `q` / `Space` `s` `l` | Quickfix / location list picker |

</details>

<details>
<summary><b>🤖 Completion and AI</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Tab` / `Shift+Tab` | Next / previous completion item; jump between snippet fields *(custom)* |
| ⭐ `Enter` | Accept the selected completion |
| `Ctrl+Space` | Open the completion menu |
| `Ctrl+e` | Close the completion menu |
| ⭐ `Ctrl+l` | Accept the AI suggestion (grey ghost text, GitHub Copilot) *(custom)* |
| `Alt+]` / `Alt+[` | Next / previous Copilot suggestion |

AI = GitHub Copilot via Neovim's native inline completion (`ai.copilot-native` extra). First time: run `:LspCopilotSignIn`.

</details>

<details>
<summary><b>🌿 Git</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `g` `g` | Lazygit: stage, commit, push, branches (project root) |
| `Space` `g` `G` | Lazygit (current folder) |
| `Space` `g` `s` | Git status |
| `Space` `g` `S` | Git stash |
| `Space` `g` `l` / `Space` `g` `L` | Git log (root / current folder) |
| ⭐ `Space` `g` `f` | History of the current file |
| ⭐ `Space` `g` `b` | Blame: who changed this line |
| `Space` `g` `h` `b` / `Space` `g` `h` `B` | Full blame for the line / whole file |
| ⭐ `]` `h` / `[` `h` | Next / previous changed hunk |
| `]` `H` / `[` `H` | Last / first hunk |
| ⭐ `Space` `g` `h` `p` | Preview the hunk inline |
| ⭐ `Space` `g` `h` `s` / `Space` `g` `h` `r` | Stage / reset the hunk (also on a selection) |
| `Space` `g` `h` `u` | Undo stage hunk |
| `Space` `g` `h` `S` / `Space` `g` `h` `R` | Stage / reset the whole file |
| `Space` `g` `d` | Changed hunks picker |
| `Space` `g` `h` `d` / `Space` `g` `h` `D` | Diff the file against the index / last commit |
| `Space` `g` `D` | Diff against origin |
| `Space` `g` `B` / `Space` `g` `Y` | Open the file on GitHub / copy its URL |
| `Space` `g` `i` / `Space` `g` `I` | GitHub issues (open / all) |
| `Space` `g` `p` / `Space` `g` `P` | GitHub pull requests (open / all) |
| `Space` `u` `G` | Toggle git signs in the gutter |

</details>

<details>
<summary><b>📑 Open files (buffers)</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Shift+h` / `Shift+l` | Previous / next buffer; same as `[b` / `]b` |
| ⭐ `Space` `,` | Buffer picker; same as `Space` `f` `b` (`Space` `f` `B` for all) |
| ⭐ `Space` `` ` `` | Flip to the last buffer; same as `Space` `b` `b` |
| `Space` `b` `j` | Pick a buffer by letter |
| `[` `B` / `]` `B` | Move the buffer left / right in the tab bar |
| ⭐ `Space` `b` `d` | Close the buffer |
| `Space` `b` `D` | Close the buffer and its window |
| `Space` `b` `o` | Close all other buffers |
| `Space` `b` `l` / `Space` `b` `r` | Close buffers to the left / right |
| `Space` `b` `p` / `Space` `b` `P` | Pin / close all unpinned buffers |

</details>

<details>
<summary><b>🪟 Splits and tabs</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `\|` / `Space` `-` | Split right / below |
| ⭐ `Ctrl+h` `j` `k` `l` | Move to the split left / down / up / right |
| `Ctrl+←` `→` `↑` `↓` | Resize the split |
| `Space` `w` `d` | Close the split |
| ⭐ `Space` `w` `m` | Zoom the split full screen; same as `Space` `u` `Z` |
| `Ctrl+w` `Space` | Window "hydra" mode: keep pressing window keys |
| `Space` `Tab` `Tab` | New tab |
| `Space` `Tab` `]` / `Space` `Tab` `[` | Next / previous tab |
| `Space` `Tab` `f` / `Space` `Tab` `l` | First / last tab |
| `Space` `Tab` `d` / `Space` `Tab` `o` | Close the tab / close other tabs |

</details>

<details>
<summary><b>📁 Folding</b></summary>

| Keys | Action |
|---|---|
| ⭐ `z` `a` | Toggle the fold under the cursor |
| `z` `o` / `z` `c` | Open / close the fold |
| ⭐ `z` `R` / `z` `M` | Open / close all folds |
| `z` `K` | Peek inside a fold; shows hover docs if not on a fold *(custom)* |

</details>

<details>
<summary><b>💻 Terminal</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Ctrl+/` | Floating scratch terminal; same as `Space` `t` `s` *(custom)* |
| `Space` `f` `t` / `Space` `f` `T` | Terminal (project root / current folder) |

</details>

<details>
<summary><b>💾 Sessions and quitting</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `q` `s` | Restore the session for this folder (reopens your files) |
| `Space` `q` `l` | Restore the last session |
| `Space` `q` `S` | Pick a session |
| `Space` `q` `d` | Don't save the current session |
| ⭐ `Space` `q` `q` | Quit all |
| `Space` `.` / `Space` `S` | Scratch buffer (toggle / pick) |

</details>

<details>
<summary><b>🎨 Appearance and toggles</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` `u` `w` | Line wrap |
| ⭐ `Space` `u` `z` | Zen mode |
| `Space` `u` `C` | Colorscheme picker |
| `Space` `u` `l` / `Space` `u` `L` | Line numbers / relative numbers |
| `Space` `u` `d` | Diagnostics on / off |
| `Space` `u` `s` | Spelling |
| `Space` `u` `f` / `Space` `u` `F` | Auto-format on save (global / this buffer) |
| `Space` `u` `h` | Inlay hints |
| `Space` `u` `g` | Indent guides |
| `Space` `u` `c` | Conceal level |
| `Space` `u` `T` | Treesitter highlight |
| `Space` `u` `b` | Dark / light background |
| `Space` `u` `D` | Dim inactive code |
| `Space` `u` `A` | Tab bar |
| `Space` `u` `a` / `Space` `u` `S` | Animations / smooth scroll |
| `Space` `u` `n` | Dismiss notifications |
| `Space` `u` `r` | Redraw and clear search highlight |
| `Space` `u` `e` / `Space` `u` `E` | Edgy side panels toggle / select |

</details>

<details>
<summary><b>🛠️ Help, plugins and tools</b></summary>

| Keys | Action |
|---|---|
| ⭐ `Space` (wait) | Show the next possible keys (which-key) |
| ⭐ `Space` `s` `k` | Search all keymaps |
| `Space` `?` | Keymaps for this buffer |
| `Space` `s` `h` | Help pages |
| `Space` `K` | Man page / docs for the word under the cursor |
| `Space` `s` `M` | Man pages |
| `Space` `n` | Notification history |
| `Space` `s` `n` `l` / `h` / `a` / `d` | Messages: last / history / all / dismiss |
| ⭐ `Space` `l` | Lazy: update and manage plugins |
| `Space` `L` | LazyVim changelog |
| `Space` `c` `m` | Mason (language tools) |
| `Space` `s` `p` | Search plugin specs |
| `Space` `s` `a` / `Space` `s` `H` / `Space` `s` `i` | Autocmds / highlight groups / icons |
| `Space` `u` `i` / `Space` `u` `I` | Inspect the highlight / syntax tree under the cursor |
| `Space` `d` `p` `p` / `h` / `s` | Profiler toggle / highlights / scratch |

</details>

### Everyday workflow

1. `nvim .` in the project, then `Space` `q` `s` to get your last open files back.
2. `Space` `Space` to open a file, `Space` `/` to find where something is used.
3. `s` + letters to jump, `g` `d` to dive into a definition, `Ctrl+o` to come back.
4. `]` `e` to the next error, `Space` `c` `a` to fix it, `Space` `c` `r` to rename.
5. `Space` `g` `g` to commit from lazygit. `Ctrl+/` for a quick terminal.

</details>
