# Custom configuration for **qutebrowser**.


config.load_autoconfig(False)

c.auto_save.session = True

"""
Colours.
"""

from dataclasses import dataclass


@dataclass
class AdwaitaDark:
    """Adwaita Dark with purple accent.

    TODO: Allow the creation of instances for both light and dark themes,
    with the different accent colours."""

    background_darker: str = "#101012"  # Not in the palette.
    background_dark: str = "#1d1d20"
    background: str = "#222226"
    overview_bg: str = "#28282c"
    header_bg: str = "#2e2e32"
    dialog_bg: str = "#36363a"
    thumbnail_bg: str = "#39393d"
    foreground: str = "#ffffff"
    foreground_dim: str = "#727280"  # Not in the palette.
    error_bg: str = "#c01c28"
    error: str = "#ff938c"
    success_bg: str = "#26a269"
    succes: str = "#78e9ab"
    warning_bg: str = "#cd9309"
    warning: str = "#ffc252"

    # I'm using "purple" as the main accent, ...
    accent_background: str = "#9141ac"
    accent_standalone: str = "#fba7ff"
    # ... and "teal" as a secondary colour.
    accent_alt_background: str = "#2190a4"
    accent_alt_standalone: str = "#7bdff4"


## Background color of the completion widget category headers.
c.colors.completion.category.bg = AdwaitaDark.background

## Bottom border color of the completion widget category headers.
c.colors.completion.category.border.bottom = AdwaitaDark.thumbnail_bg

## Top border color of the completion widget category headers.
c.colors.completion.category.border.top = AdwaitaDark.background_dark

## Foreground color of completion widget category headers.
c.colors.completion.category.fg = AdwaitaDark.foreground

## Background color of the completion widget for even rows.
c.colors.completion.even.bg = AdwaitaDark.background

## Text color of the completion widget. May be a single color to use for
## all columns or a list of three colors, one for each column.
c.colors.completion.fg = [
    AdwaitaDark.foreground,
    AdwaitaDark.foreground,
    AdwaitaDark.foreground,
]

## Background color of the selected completion item.
c.colors.completion.item.selected.bg = AdwaitaDark.overview_bg

## Bottom border color of the selected completion item.
c.colors.completion.item.selected.border.bottom = AdwaitaDark.thumbnail_bg

## Top border color of the selected completion item.
c.colors.completion.item.selected.border.top = AdwaitaDark.thumbnail_bg

## Foreground color of the selected completion item.
c.colors.completion.item.selected.fg = AdwaitaDark.foreground

## Foreground color of the matched text in the selected completion item.
c.colors.completion.item.selected.match.fg = AdwaitaDark.accent_alt_standalone

## Foreground color of the matched text in the completion.
c.colors.completion.match.fg = AdwaitaDark.accent_standalone

## Background color of the completion widget for odd rows.
c.colors.completion.odd.bg = AdwaitaDark.background

## Color of the scrollbar in the completion view.
c.colors.completion.scrollbar.bg = AdwaitaDark.background_darker

## Color of the scrollbar handle in the completion view.
c.colors.completion.scrollbar.fg = AdwaitaDark.accent_standalone

## Background color of the statusbar in caret mode.
# c.colors.statusbar.caret.bg = 'purple'

## Foreground color of the statusbar in caret mode.
# c.colors.statusbar.caret.fg = 'white'

## Background color of the statusbar in caret mode with a selection.
# c.colors.statusbar.caret.selection.bg = '#a12dff'

## Foreground color of the statusbar in caret mode with a selection.
# c.colors.statusbar.caret.selection.fg = 'white'

## Background color of the statusbar in command mode.
c.colors.statusbar.command.bg = AdwaitaDark.background_darker

## Foreground color of the statusbar in command mode.
c.colors.statusbar.command.fg = AdwaitaDark.foreground

## Background color of the statusbar in private browsing + command mode.
c.colors.statusbar.command.private.bg = AdwaitaDark.accent_background

## Foreground color of the statusbar in private browsing + command mode.
c.colors.statusbar.command.private.fg = AdwaitaDark.foreground

## Background color of the statusbar in insert mode.
c.colors.statusbar.insert.bg = AdwaitaDark.background_dark

## Foreground color of the statusbar in insert mode.
c.colors.statusbar.insert.fg = AdwaitaDark.accent_alt_standalone

## Background color of the statusbar.
c.colors.statusbar.normal.bg = AdwaitaDark.background_dark

## Foreground color of the statusbar.
c.colors.statusbar.normal.fg = AdwaitaDark.foreground_dim

## Background color of the statusbar in passthrough mode.
# c.colors.statusbar.passthrough.bg = 'darkblue'

## Foreground color of the statusbar in passthrough mode.
# c.colors.statusbar.passthrough.fg = 'white'

## Background color of the statusbar in private browsing mode.
c.colors.statusbar.private.bg = AdwaitaDark.accent_background

## Foreground color of the statusbar in private browsing mode.
c.colors.statusbar.private.fg = AdwaitaDark.foreground

## Background color of the progress bar.
c.colors.statusbar.progress.bg = AdwaitaDark.background_dark

## Foreground color of the URL in the statusbar on error.
c.colors.statusbar.url.error.fg = AdwaitaDark.error

## Default foreground color of the URL in the statusbar.
c.colors.statusbar.url.fg = AdwaitaDark.foreground_dim

## Foreground color of the URL in the statusbar for hovered links.
c.colors.statusbar.url.hover.fg = AdwaitaDark.accent_alt_standalone

## Foreground color of the URL in the statusbar on successful load
## (http).
c.colors.statusbar.url.success.http.fg = AdwaitaDark.warning_bg

## Foreground color of the URL in the statusbar on successful load
## (https).
c.colors.statusbar.url.success.https.fg = AdwaitaDark.accent_standalone

## Foreground color of the URL in the statusbar when there's a warning.
c.colors.statusbar.url.warn.fg = AdwaitaDark.warning

## Background color of the tab bar.
c.colors.tabs.bar.bg = AdwaitaDark.background_dark

## Background color of unselected even tabs.
c.colors.tabs.even.bg = AdwaitaDark.background

## Foreground color of unselected even tabs.
c.colors.tabs.even.fg = AdwaitaDark.foreground

## Color for the tab indicator on errors.
c.colors.tabs.indicator.error = AdwaitaDark.error

## Color gradient start for the tab indicator.
c.colors.tabs.indicator.start = AdwaitaDark.accent_alt_standalone

## Color gradient end for the tab indicator.
c.colors.tabs.indicator.stop = AdwaitaDark.accent_standalone

## Color gradient interpolation system for the tab indicator.
## Valid values:
##   - rgb: Interpolate in the RGB color system.
##   - hsv: Interpolate in the HSV color system.
##   - hsl: Interpolate in the HSL color system.
##   - none: Don't show a gradient.
c.colors.tabs.indicator.system = "rgb"

## Background color of unselected odd tabs.
c.colors.tabs.odd.bg = AdwaitaDark.background

## Foreground color of unselected odd tabs.
c.colors.tabs.odd.fg = AdwaitaDark.foreground

## Background color of pinned unselected even tabs.
c.colors.tabs.pinned.even.bg = AdwaitaDark.header_bg

## Foreground color of pinned unselected even tabs.
c.colors.tabs.pinned.even.fg = AdwaitaDark.foreground

## Background color of pinned unselected odd tabs.
c.colors.tabs.pinned.odd.bg = AdwaitaDark.header_bg

## Foreground color of pinned unselected odd tabs.
c.colors.tabs.pinned.odd.fg = AdwaitaDark.foreground

## Background color of pinned selected even tabs.
c.colors.tabs.pinned.selected.even.bg = AdwaitaDark.dialog_bg

## Foreground color of pinned selected even tabs.
c.colors.tabs.pinned.selected.even.fg = AdwaitaDark.foreground

## Background color of pinned selected odd tabs.
c.colors.tabs.pinned.selected.odd.bg = AdwaitaDark.dialog_bg

## Foreground color of pinned selected odd tabs.
c.colors.tabs.pinned.selected.odd.fg = AdwaitaDark.foreground

## Background color of selected even tabs.
c.colors.tabs.selected.even.bg = AdwaitaDark.header_bg

## Foreground color of selected even tabs.
c.colors.tabs.selected.even.fg = AdwaitaDark.foreground

## Background color of selected odd tabs.
c.colors.tabs.selected.odd.bg = AdwaitaDark.header_bg

## Foreground color of selected odd tabs.
c.colors.tabs.selected.odd.fg = AdwaitaDark.foreground

## Padding (in pixels) of the scrollbar handle in the completion window.
c.completion.scrollbar.padding = 4

## Width (in pixels) of the scrollbar in the completion window.
c.completion.scrollbar.width = 12

## Default font families to use. Whenever "default_family" is used in a
## font setting, it's replaced with the fonts listed here. If set to an
## empty value, a system-specific monospace default is used.
## Type: List of Font, or Font
c.fonts.default_family = ["P052"]

## Default font size to use. Whenever "default_size" is used in a font
## setting, it's replaced with the size listed here. Valid values are
## either a float value with a "pt" suffix, or an integer value with a
## "px" suffix.
## Type: String
c.fonts.default_size = "12pt"

## Padding (in pixels) for the statusbar.
## Type: Padding
c.statusbar.padding = {"top": 4, "bottom": 4, "left": 4, "right": 4}

## Scaling factor for favicons in the tab bar. The tab size is unchanged,
## so big favicons also require extra `tabs.padding`.
## Type: Float
c.tabs.favicons.scale = 0.8

## Padding (in pixels) for tab indicators.
## Type: Padding
c.tabs.indicator.padding = {"top": 2, "bottom": 2, "left": 0, "right": 8}

## Padding (in pixels) around text for tabs.
## Type: Padding
c.tabs.padding = {"top": 8, "bottom": 8, "left": 8, "right": 8}

## Hide the window decoration.  This setting requires a restart on
## Wayland.
## Type: Bool
c.window.hide_decoration = True
