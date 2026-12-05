# Custom configuration for **qutebrowser**.


config.load_autoconfig(False)

c.auto_save.session = True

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

"""
Colours.
"""

from dataclasses import dataclass


@dataclass
class AdwaitaDark:
    """Adwaita Dark with purple accent.

    TODO: Allow the creation of instances for both light and dark themes,
    with the different accent colours."""

    background_dark: str = "#1d1d20"
    background: str = "#222226"
    overview_bg: str = "#28282c"
    header_bg: str = "#2e2e32"
    dialog_bg: str = "#36363a"
    thumbnail_bg: str = "#39393d"
    foreground: str = "#ffffff"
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
c.colors.completion.scrollbar.bg = AdwaitaDark.background_dark

## Color of the scrollbar handle in the completion view.
c.colors.completion.scrollbar.fg = AdwaitaDark.accent_standalone
