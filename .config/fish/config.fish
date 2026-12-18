set -gx fish_user_paths ~/.local/scripts ~/.local/bin ~/go/bin ~/.cargo/bin ~/development/flutter/bin /opt/flutter/bin ~/.pub-cache/bin $fish_user_paths /opt/homebrew/bin ~/snap/bin /usr/local/go/bin/bin/

# Android & Flutter SDK
set -gx ANDROID_HOME $HOME/Android/Sdk
set -gx ANDROID_SDK_ROOT $HOME/Android/Sdk
set -gx JAVA_HOME /usr/lib/jvm/java-17-openjdk
fish_add_path $HOME/development/flutter/bin $ANDROID_HOME/cmdline-tools/latest/bin $ANDROID_HOME/platform-tools

set -u fish_color_command blue
set -u fish_color_command_current cyan
set -u fish_color_autosuggestion "#8a8a8a"
function fish_user_key_bindings
    fish_vi_key_bindings
end

if status is-interactive
    atuin init fish | source
end

if status is-interactive
    and not set -q TMUX
    exec tmux new-session -A -s main
end

# NVIM
set -gx EDITOR nvim

# ---- pyenv ----
set -Ux PYENV_ROOT $HOME/.pyenv

# Make pyenv available
if test -d $PYENV_ROOT/bin
    fish_add_path $PYENV_ROOT/bin
end

# Initialize pyenv only if it exists
if status --is-interactive; and command -q pyenv
    pyenv init - | source
end

# pnpm
set -gx PNPM_HOME "/home/diwash/.local/share/pnpm"
if not string match -q -- $PNPM_HOME $PATH
    set -gx PATH "$PNPM_HOME" $PATH
end
# pnpm end

# Bai API key for Codex's Bai model provider.
set -gx BAI_API_KEY 'sk-132xgk46vgiuanah60bdweh313rjvakw'

# Grepsr
alias gtest="gcli crawler test -s"
alias gdeploy="gcli crawler deploy -s"

# kimi-code
fish_add_path -g "/home/diwash/.kimi-code/bin"

# Alt-e: edit current command line in nvim
bind \ee edit_command_buffer

# opencode
fish_add_path /home/diwash/.opencode/bin


# QODER_DISPATCHER_PATH v1
fish_add_path -p -m $HOME/.qoder/entry
# END QODER_DISPATCHER_PATH v1
