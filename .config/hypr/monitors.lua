-- See https://wiki.hypr.land/Configuring/Basics/Monitors/
-- List current monitors and supported resolutions with: hyprctl monitors all

local omarchy_gdk_scale = 1
local omarchy_monitor_scale = 1

hl.env("GDK_SCALE", tostring(omarchy_gdk_scale))

-- Internal laptop screen at (0, 0)
hl.monitor({ output = "eDP-2", mode = "preferred", position = "0x0", scale = omarchy_monitor_scale })

-- Secondary / External monitor placed directly ABOVE the laptop screen (0, -1080)
hl.monitor({ output = "HDMI-A-1", mode = "preferred", position = "0x-1080", scale = omarchy_monitor_scale })

-- Fallback for any other connected monitors
hl.monitor({ output = "", mode = "preferred", position = "auto", scale = omarchy_monitor_scale })
