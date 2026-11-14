local M = { slots = 10 }

function M.workspace_id(monitor, slot)
  return slot
end

function M.focus(slot)
  return hl.dsp.focus({ workspace = tostring(slot) })
end

function M.move_window(slot)
  return hl.dsp.window.move({ workspace = tostring(slot) })
end

function M.move_to_monitor(direction)
  return hl.dsp.workspace.move({ monitor = direction })
end

function M.move_window_to_monitor(direction)
  return hl.dsp.window.move({ monitor = direction })
end

function M.reconcile() end

o.workspaces = M
return M
