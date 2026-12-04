-- Keymaps are automatically loaded on the VeryLazy event
-- Default keymaps that are always set: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/keymaps.lua
-- Add any additional keymaps here

-- set keymap options
local opts = { noremap = true, silent = true }

-- Move code up and down
vim.keymap.set("n", "<C-S-Down>", ":m .+1<CR>==", opts)
vim.keymap.set("n", "<C-S-Up>", ":m .-2<CR>==", opts)
vim.keymap.set("x", "<C-S-Down>", ":m '>+1<CR>gv=gv", opts)
vim.keymap.set("x", "<C-S-Up>", ":m '<-2<CR>gv=gv", opts)

vim.keymap.set("i", "<C-BS>", "<C-w>", opts)

-- Undo / redo like typical editors: Ctrl+Z undo, Ctrl+R redo (normal, visual, insert)
vim.keymap.set({ "n", "x" }, "<C-z>", "u", opts)
vim.keymap.set({ "n", "x" }, "<C-r>", "<C-r>", opts)
vim.keymap.set("i", "<C-z>", "<C-o>u", opts)
vim.keymap.set("i", "<C-r>", "<C-o><C-r>", opts)

-- Smaller undo steps while typing: break the undo chain at punctuation,
-- so Ctrl+Z doesn't wipe out a whole insert session at once
for _, ch in ipairs({ ",", ".", ";", "!", "?" }) do
  vim.keymap.set("i", ch, ch .. "<C-g>u", opts)
end

-- AI inline completion (GitHub Copilot, native LSP; see ai.copilot-native extra in config/lazy.lua)
-- Ctrl+L accepts the grey ghost-text suggestion; falls through if there is none.
vim.keymap.set("i", "<C-l>", function()
  if not vim.lsp.inline_completion.get() then
    return "<C-l>"
  end
end, { expr = true, silent = true, desc = "Accept Copilot Suggestion" })
