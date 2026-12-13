hl.on("hyprland.start", function()
    hl.exec_cmd("dbus-update-activation-environment WAYLAND_DISPLAY XDG_CURRENT_DESKTOP")

    hl.exec_cmd("pipewire")
    hl.exec_cmd("pipewire-pulse")
    hl.exec_cmd("wireplumber")

    hl.exec_cmd("mpd --no-daemon")

    hl.exec_cmd("xdg-desktop-portal-hyprland")
    hl.exec_cmd("xdg-desktop-portal")

    hl.exec_cmd("hyprpaper")
end)