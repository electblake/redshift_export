[ ]
[ ]

[Skip to content](#tutorial)

[![logo](../images/icons/logo light transparent.svg)](.. "Textual")

Textual

Tutorial

Initializing search

[GitHub](https://github.com/textualize/textual/ "Go to repository")

* [Home](..)
* [Introduction](../getting_started/)
* [Tutorial](./)
* [Guide](../guide/)
* [Widgets](../widget_gallery/)
* [Reference](../reference/)
* [API](../api/)
* [How To](../how-to/)
* [FAQ](../FAQ/)
* [Roadmap](../roadmap/)
* [Blog](../blog/)

[![logo](../images/icons/logo light transparent.svg)](.. "Textual")
Textual

[GitHub](https://github.com/textualize/textual/ "Go to repository")

* [Home](..)
* [ ]

  Introduction

  Introduction
  + [Getting started](../getting_started/)
  + [Help](../help/)
* [ ]

  Tutorial

  [Tutorial](./)

  Table of contents
  + [Video series](#video-series)
  + [Stopwatch Application](#stopwatch-application)

    - [Get the code](#get-the-code)
  + [Type hints (in brief)](#type-hints-in-brief)
  + [The App class](#the-app-class)

    - [A closer look at the App class](#a-closer-look-at-the-app-class)
  + [Designing a UI with widgets](#designing-a-ui-with-widgets)

    - [Custom widgets](#custom-widgets)

      * [The buttons](#the-buttons)
    - [Composing the widgets](#composing-the-widgets)
    - [The unstyled app](#the-unstyled-app)
  + [Writing Textual CSS](#writing-textual-css)

    - [CSS basics](#css-basics)
    - [Dynamic CSS](#dynamic-css)
    - [Manipulating classes](#manipulating-classes)
  + [Reactive attributes](#reactive-attributes)

    - [Wiring buttons](#wiring-buttons)
  + [Dynamic widgets](#dynamic-widgets)
  + [What next?](#what-next)
* [ ]

  [Guide](../guide/)

  Guide
  + [Devtools](../guide/devtools/)
  + [App Basics](../guide/app/)
  + [Styles](../guide/styles/)
  + [Textual CSS](../guide/CSS/)
  + [DOM Queries](../guide/queries/)
  + [Layout](../guide/layout/)
  + [Events and Messages](../guide/events/)
  + [Input](../guide/input/)
  + [Actions](../guide/actions/)
  + [Reactivity](../guide/reactivity/)
  + [Themes](../guide/design/)
  + [Widgets](../guide/widgets/)
  + [Content](../guide/content/)
  + [Animation](../guide/animation/)
  + [Screens](../guide/screens/)
  + [Workers](../guide/workers/)
  + [Command Palette](../guide/command_palette/)
  + [Testing](../guide/testing/)
* [Widgets](../widget_gallery/)
* [ ]

  [Reference](../reference/)

  Reference
  + [ ]

    [CSS Types](../css_types/)

    CSS Types
    - [<border>](../css_types/border/)
    - [<color>](../css_types/color/)
    - [<hatch>](../css_types/hatch/)
    - [<horizontal>](../css_types/horizontal/)
    - [<integer>](../css_types/integer/)
    - [<keyline>](../css_types/keyline/)
    - [<name>](../css_types/name/)
    - [<number>](../css_types/number/)
    - [<overflow>](../css_types/overflow/)
    - [<pointer>](../css_types/pointer/)
    - [<position>](../css_types/position/)
    - [<percentage>](../css_types/percentage/)
    - [<scalar>](../css_types/scalar/)
    - [<text-align>](../css_types/text_align/)
    - [<text-style>](../css_types/text_style/)
    - [<vertical>](../css_types/vertical/)
  + [ ]

    [Events](../events/)

    Events
    - [AppBlur](../events/app_blur/)
    - [AppFocus](../events/app_focus/)
    - [Blur](../events/blur/)
    - [Click](../events/click/)
    - [DescendantBlur](../events/descendant_blur/)
    - [DescendantFocus](../events/descendant_focus/)
    - [Enter](../events/enter/)
    - [Focus](../events/focus/)
    - [Hide](../events/hide/)
    - [Key](../events/key/)
    - [Leave](../events/leave/)
    - [Load](../events/load/)
    - [Mount](../events/mount/)
    - [MouseCapture](../events/mouse_capture/)
    - [MouseDown](../events/mouse_down/)
    - [MouseMove](../events/mouse_move/)
    - [MouseRelease](../events/mouse_release/)
    - [MouseScrollDown](../events/mouse_scroll_down/)
    - [MouseScrollUp](../events/mouse_scroll_up/)
    - [MouseUp](../events/mouse_up/)
    - [Paste](../events/paste/)
    - [Print](../events/print/)
    - [Resize](../events/resize/)
    - [ScreenResume](../events/screen_resume/)
    - [ScreenSuspend](../events/screen_suspend/)
    - [Show](../events/show/)
    - [Unmount](../events/unmount/)
  + [ ]

    [Styles](../styles/)

    Styles
    - [Align](../styles/align/)
    - [Background](../styles/background/)
    - [Background-tint](../styles/background_tint/)
    - [Border](../styles/border/)
    - [Border-subtitle-align](../styles/border_subtitle_align/)
    - [Border-subtitle-background](../styles/border_subtitle_background/)
    - [Border-subtitle-color](../styles/border_subtitle_color/)
    - [Border-subtitle-style](../styles/border_subtitle_style/)
    - [Border-title-align](../styles/border_title_align/)
    - [Border-title-background](../styles/border_title_background/)
    - [Border-title-color](../styles/border_title_color/)
    - [Border-title-style](../styles/border_title_style/)
    - [Box-sizing](../styles/box_sizing/)
    - [Color](../styles/color/)
    - [Content-align](../styles/content_align/)
    - [Display](../styles/display/)
    - [Dock](../styles/dock/)
    - [ ]

      [Grid](../styles/grid/)

      Grid
      * [Column-span](../styles/grid/column_span/)
      * [Grid-columns](../styles/grid/grid_columns/)
      * [Grid-gutter](../styles/grid/grid_gutter/)
      * [Grid-rows](../styles/grid/grid_rows/)
      * [Grid-size](../styles/grid/grid_size/)
      * [Row-span](../styles/grid/row_span/)
    - [Hatch](../styles/hatch/)
    - [Height](../styles/height/)
    - [Keyline](../styles/keyline/)
    - [Layer](../styles/layer/)
    - [Layers](../styles/layers/)
    - [Layout](../styles/layout/)
    - [ ]

      [Links](../styles/links/)

      Links
      * [Link-background](../styles/links/link_background/)
      * [Link-background-hover](../styles/links/link_background_hover/)
      * [Link-color](../styles/links/link_color/)
      * [Link-color-hover](../styles/links/link_color_hover/)
      * [Link-style](../styles/links/link_style/)
      * [Link-style-hover](../styles/links/link_style_hover/)
    - [Margin](../styles/margin/)
    - [Max-height](../styles/max_height/)
    - [Max-width](../styles/max_width/)
    - [Min-height](../styles/min_height/)
    - [Min-width](../styles/min_width/)
    - [Offset](../styles/offset/)
    - [Opacity](../styles/opacity/)
    - [Outline](../styles/outline/)
    - [Overflow](../styles/overflow/)
    - [Padding](../styles/padding/)
    - [Pointer](../styles/pointer/)
    - [Position](../styles/position/)
    - [ ]

      [Scrollbar colors](../styles/scrollbar_colors/)

      Scrollbar colors
      * [Scrollbar-background](../styles/scrollbar_colors/scrollbar_background/)
      * [Scrollbar-background-active](../styles/scrollbar_colors/scrollbar_background_active/)
      * [Scrollbar-background-hover](../styles/scrollbar_colors/scrollbar_background_hover/)
      * [Scrollbar-color](../styles/scrollbar_colors/scrollbar_color/)
      * [Scrollbar-color-active](../styles/scrollbar_colors/scrollbar_color_active/)
      * [Scrollbar-color-hover](../styles/scrollbar_colors/scrollbar_color_hover/)
      * [Scrollbar-corner-color](../styles/scrollbar_colors/scrollbar_corner_color/)
    - [Scrollbar-gutter](../styles/scrollbar_gutter/)
    - [Scrollbar-size](../styles/scrollbar_size/)
    - [Scrollbar-visibility](../styles/scrollbar_visibility/)
    - [Text-align](../styles/text_align/)
    - [Text-opacity](../styles/text_opacity/)
    - [Text-overflow](../styles/text_overflow/)
    - [Text-wrap](../styles/text_wrap/)
    - [Text-style](../styles/text_style/)
    - [Tint](../styles/tint/)
    - [Visibility](../styles/visibility/)
    - [Width](../styles/width/)
  + [ ]

    [Widgets](../widgets/)

    Widgets
    - [Button](../widgets/button/)
    - [Checkbox](../widgets/checkbox/)
    - [Collapsible](../widgets/collapsible/)
    - [ContentSwitcher](../widgets/content_switcher/)
    - [DataTable](../widgets/data_table/)
    - [Digits](../widgets/digits/)
    - [DirectoryTree](../widgets/directory_tree/)
    - [Footer](../widgets/footer/)
    - [Header](../widgets/header/)
    - [Input](../widgets/input/)
    - [Label](../widgets/label/)
    - [Link](../widgets/link/)
    - [ListItem](../widgets/list_item/)
    - [ListView](../widgets/list_view/)
    - [LoadingIndicator](../widgets/loading_indicator/)
    - [Log](../widgets/log/)
    - [MarkdownViewer](../widgets/markdown_viewer/)
    - [Markdown](../widgets/markdown/)
    - [MaskedInput](../widgets/masked_input/)
    - [OptionList](../widgets/option_list/)
    - [Placeholder](../widgets/placeholder/)
    - [Pretty](../widgets/pretty/)
    - [ProgressBar](../widgets/progress_bar/)
    - [RadioButton](../widgets/radiobutton/)
    - [RadioSet](../widgets/radioset/)
    - [RichLog](../widgets/rich_log/)
    - [Rule](../widgets/rule/)
    - [Select](../widgets/select/)
    - [SelectionList](../widgets/selection_list/)
    - [Sparkline](../widgets/sparkline/)
    - [Static](../widgets/static/)
    - [Switch](../widgets/switch/)
    - [TabbedContent](../widgets/tabbed_content/)
    - [Tabs](../widgets/tabs/)
    - [TextArea](../widgets/text_area/)
    - [Toast](../widgets/toast/)
    - [Tree](../widgets/tree/)
* [ ]

  [API](../api/)

  API
  + [textual.app](../api/app/)
  + [textual.await\_complete](../api/await_complete/)
  + [textual.await\_remove](../api/await_remove/)
  + [textual.binding](../api/binding/)
  + [textual.cache](../api/cache/)
  + [textual.color](../api/color/)
  + [textual.command](../api/command/)
  + [textual.constants](../api/constants/)
  + [textual.containers](../api/containers/)
  + [textual.compose](../api/compose/)
  + [textual.content](../api/content/)
  + [textual.coordinate](../api/coordinate/)
  + [textual.dom](../api/dom_node/)
  + [textual.events](../api/events/)
  + [textual.errors](../api/errors/)
  + [textual.filter](../api/filter/)
  + [textual.fuzzy](../api/fuzzy_matcher/)
  + [textual.geometry](../api/geometry/)
  + [textual.getters](../api/getters/)
  + [textual.highlight](../api/highlight/)
  + [textual.layout](../api/layout/)
  + [textual.lazy](../api/lazy/)
  + [textual](../api/logger/)
  + [textual.logging](../api/logging/)
  + [textual.map\_geometry](../api/map_geometry/)
  + [textual.markup](../api/markup/)
  + [textual.message\_pump](../api/message_pump/)
  + [textual.message](../api/message/)
  + [textual.on](../api/on/)
  + [textual.pilot](../api/pilot/)
  + [textual.css.query](../api/query/)
  + [textual.reactive](../api/reactive/)
  + [textual.renderables](../api/renderables/)
  + [textual.screen](../api/screen/)
  + [textual.scrollbar](../api/scrollbar/)
  + [textual.scroll\_view](../api/scroll_view/)
  + [textual.signal](../api/signal/)
  + [textual.strip](../api/strip/)
  + [textual.suggester](../api/suggester/)
  + [textual.system\_commands](../api/system_commands_source/)
  + [textual.timer](../api/timer/)
  + [textual.types](../api/types/)
  + [textual.validation](../api/validation/)
  + [textual.walk](../api/walk/)
  + [textual.widget](../api/widget/)
  + [textual.work](../api/work/)
  + [textual.worker](../api/worker/)
  + [textual.worker\_manager](../api/worker_manager/)
* [ ]

  [How To](../how-to/)

  How To
  + [Center things](../how-to/center-things/)
  + [Design a Layout](../how-to/design-a-layout/)
  + [Package a Textual app with Hatch](../how-to/package-with-hatch/)
  + [Render and compose](../how-to/render-and-compose/)
  + [Style Inline Apps](../how-to/style-inline-apps/)
  + [Save time with Textual containers](../how-to/work-with-containers/)
* [FAQ](../FAQ/)
* [Roadmap](../roadmap/)
* [ ]

  [Blog](../blog/)

  Blog
  + [ ]

    Archive

    Archive
    - [2025](../blog/archive/2025/)
    - [2024](../blog/archive/2024/)
    - [2023](../blog/archive/2023/)
    - [2022](../blog/archive/2022/)
  + [ ]

    Categories

    Categories
    - [DevLog](../blog/category/devlog/)
    - [News](../blog/category/news/)
    - [Release](../blog/category/release/)

Table of contents

* [Video series](#video-series)
* [Stopwatch Application](#stopwatch-application)

  + [Get the code](#get-the-code)
* [Type hints (in brief)](#type-hints-in-brief)
* [The App class](#the-app-class)

  + [A closer look at the App class](#a-closer-look-at-the-app-class)
* [Designing a UI with widgets](#designing-a-ui-with-widgets)

  + [Custom widgets](#custom-widgets)

    - [The buttons](#the-buttons)
  + [Composing the widgets](#composing-the-widgets)
  + [The unstyled app](#the-unstyled-app)
* [Writing Textual CSS](#writing-textual-css)

  + [CSS basics](#css-basics)
  + [Dynamic CSS](#dynamic-css)
  + [Manipulating classes](#manipulating-classes)
* [Reactive attributes](#reactive-attributes)

  + [Wiring buttons](#wiring-buttons)
* [Dynamic widgets](#dynamic-widgets)
* [What next?](#what-next)

# Tutorial[¶](#tutorial "Permanent link")

Welcome to the Textual Tutorial!

By the end of this page you should have a solid understanding of app development with Textual.

Quote

If you want people to build things, make it fun.

— **Will McGugan** (creator of Rich and Textual)

## Video series[¶](#video-series "Permanent link")

This tutorial has an accompanying [video series](https://www.youtube.com/playlist?list=PLHhDR_Q5Me1MxO4LmfzMNNQyKfwa275Qe) which covers the same content.

## Stopwatch Application[¶](#stopwatch-application "Permanent link")

We're going to build a stopwatch application. This application should show a list of stopwatches with buttons to start, stop, and reset the stopwatches. We also want the user to be able to add and remove stopwatches as required.

This will be a simple yet **fully featured** app — you could distribute this app if you wanted to!

Here's what the finished app will look like:

stopwatch.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╶╮ ╷ ╷ ╶─┐╭─╮
 Stop │ ││ │ : │ ││ │ :  │ ╰─┤   ││ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╶┴╴  ╵•  ╵╰─╯

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╶╮ ╶╮  ╭─╴╭─╮
 Stop │ ││ │ : │ ││ │ :  │  │  ├─╮│ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╶┴╴╶┴╴•╰─╯╰─╯

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╶─┐ ╭─╴╶─╮
 Stop │ ││ │ : │ ││ │ : │ │  │ ╰─╮ ─┤
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯  ╵•╶─╯╶─╯

 d Toggle dark mode  a Add  r Remove ▏^p palette

Info

Did you notice the `^p palette` at the bottom right hand corner?
This is the [Command Palette](../guide/command_palette/).
You can think of it as a dedicated command prompt for your app.

### Get the code[¶](#get-the-code "Permanent link")

If you want to try the finished Stopwatch app and follow along with the code, first make sure you have [Textual installed](../getting_started/) then check out the [Textual](https://github.com/Textualize/textual) repository:

With the repository cloned, navigate to `docs/examples/tutorial` and run `stopwatch.py`.

```
cd textual/docs/examples/tutorial
python stopwatch.py
```

## Type hints (in brief)[¶](#type-hints-in-brief "Permanent link")

Tip

Type hints are entirely optional in Textual. We've included them in the example code but it's up to you whether you add them to your own projects.

We're a big fan of Python type hints at Textualize. If you haven't encountered type hinting, it's a way to express the types of your data, parameters, and return values. Type hinting allows tools like [mypy](https://mypy.readthedocs.io/en/stable/) to catch bugs before your code runs.

The following function contains type hints:

```
def repeat(text: str, count: int) -> str:
    """Repeat a string a given number of times."""
    return text * count
```

Parameter types follow a colon. So `text: str` indicates that `text` requires a string and `count: int` means that `count` requires an integer.

Return types follow `->`. So `-> str:` indicates this method returns a string.

## The App class[¶](#the-app-class "Permanent link")

The first step in building a Textual app is to import and extend the `App` class. Here's a basic app class we will use as a starting point for the stopwatch app.

stopwatch01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

If you run this code, you should see something like the following:

stopwatch01.py

⭘StopwatchApp

 d Toggle dark mode ▏^p palette

Hit the `D` key to toggle between light and dark themes.

stopwatch01.py

⭘StopwatchApp

 d Toggle dark mode ▏^p palette

Hit `Ctrl`+`Q` to exit the app and return to the command prompt.

### A closer look at the App class[¶](#a-closer-look-at-the-app-class "Permanent link")

Let's examine `stopwatch01.py` in more detail.

stopwatch01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

The first line imports `App` class, which is the base class for all Textual apps.
The second line imports two builtin widgets: [`Footer`](../widgets/footer/) which shows a bar at the bottom of the screen with bound keys, and [`Header`](../widgets/header/) which shows a title at the top of the screen.
Widgets are re-usable components responsible for managing a part of the screen.
We will cover how to build widgets in this tutorial.

The following lines define the app itself:

stopwatch01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

The App class is where most of the logic of Textual apps is written. It is responsible for loading configuration, setting up widgets, handling keys, and more.

Here's what the above app defines:

* `BINDINGS` is a list of tuples that maps (or *binds*) keys to actions in your app. The first value in the tuple is the key; the second value is the name of the action; the final value is a short description. We have a single binding which maps the `D` key on to the "toggle\_dark" action. See [key bindings](../guide/input/#bindings) in the guide for details.
* `compose()` is where we construct a user interface with widgets. The `compose()` method may return a list of widgets, but it is generally easier to *yield* them (making this method a generator). In the example code we yield an instance of each of the widget classes we imported, i.e. `Header()` and `Footer()`.
* `action_toggle_dark()` defines an *action* method. Actions are methods beginning with `action_` followed by the name of the action. The `BINDINGS` list above tells Textual to run this action when the user hits the `D` key. See [actions](../guide/actions/) in the guide for details.

stopwatch01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

The final three lines create an instance of the app and calls the [run()](../api/app/#textual.app.App.run "            run") method which puts your terminal into *application mode* and runs the app until you exit with `Ctrl`+`Q`. This happens within a `__name__ == "__main__"` block so we could run the app with `python stopwatch01.py` or import it as part of a larger project.

## Designing a UI with widgets[¶](#designing-a-ui-with-widgets "Permanent link")

Textual has a large number of [builtin widgets](../widget_gallery/).
For our app we will need new widgets, which we can create by extending and combining the builtin widgets.

Before we dive into building widgets, let's first sketch a design for the app — so we know what we're aiming for.

eyJ2ZXJzaW9uIjoiMSIsImVuY29kaW5nIjoiYnN0cmluZyIsImNvbXByZXNzZWQiOnRydWUsImVuY29kZWQiOiJ4nNVcXGlP40pcdTAwMTb93r9cdTAwMDIxX2akxq/2paXRqFx1MDAwM4R9XHUwMDBiW8PMXHUwMDEzMrFDXGbxguNA4Kn/+5SddOwktuM4S/tFLVx1MDAxYVxcjuu66tx77lJVf33Z2NhcZj48c/PbxqbZb+pcdTAwMWTL8PX3za/h9TfT71quo5pQ9HfX7fnN6M52XHUwMDEweN1vf/xh6/6LXHUwMDE5eFx1MDAxZL1pam9Wt6d3ukHPsFxcrenaf1iBaXf/XHUwMDEz/jzVbfPfnmtcdTAwMWKBr8WdbJmGXHUwMDE1uP6gL7Nj2qZcdTAwMTN01dP/q/7e2Pgr+pmQzjebge48dczoXHUwMDBiUVMsIFx1MDAwNmzy6qnrRMJcbi5cdTAwMDWFXGaR0VxyVndHdVx1MDAxN5iGam0pkc24Jby0+aizxo/G/VPr6uX83Hu/ueqSPo97bVmdzmXw0Ymk6rrqZeK2buC7L+atZVx1MDAwNG3VXG4nrmd9y3d7T23H7HbHvuN6etNcbj7Ca1x1MDAwMIyuXHUwMDBlhuDbRnylXHUwMDFmTlx1MDAxMCdcdTAwMWFkXHUwMDAwUoboqCH8KpJcXCOEYpi4Plx1MDAxMGbb7ajBV8L8XHUwMDAzRJ9YnEe9+fKkZHKM+Fx1MDAxZVx1MDAwMpqAJlx1MDAwNuF9+IqqQ1xyy4lcdTAwMGXapvXUXHUwMDBlXHUwMDA2gmtcdTAwMWNcbp7o24yGXHUwMDFkXCLEOUFcYqNRS9ijd2BEXGL4c3Lg2rrvXHJcdTAwMDdos1x1MDAxYv6RkDZcdTAwMTR0d1x1MDAxMj5JXGIlpvag2/C2m5+HRzdcdTAwMTf1t7uL8114vnc4etZcdTAwMTjedN933zdHLT+Hv8Wi9TxDXHUwMDFmgFxiMlx1MDAwNiRcdTAwMTaSXHUwMDEwgmNcdTAwMWN2LOdFNTq9Tie+5jZfYtxFV39+LYF3gmBcdTAwMTbeJVx1MDAxNYJQSorj3XrEnty37P7JsSlcdTAwMWT97NV7/VGvON5cdTAwMDXRXHUwMDA0wXxcdTAwMWPsXHUwMDE4YlxyYyqT18uAvaVTRNE02JWGTWOcsSlwc8FcdTAwMDRUUCDrXHUwMDAy9y/MXHUwMDA0Zj9cdTAwMThH82CG67KPb+3+/bFcclx1MDAwZnZunFx1MDAwN3v/sL01XHUwMDE3tlx1MDAxOVx1MDAwNVxigWVhe0zOYmZcdTAwMWMqXHUwMDExXHUwMDE4R1x1MDAxY4nCuE5/63RcXLf1Zrvnm1VAtkxDNlZ4X1x1MDAxY9mBrztdT/dcdTAwMTWaUtBNU9CN8LTpJlAqky9WgO5lXHUwMDAyMJ5n11x0Lq3PcKhcdTAwMTNcdTAwMGZcYq/WddvqfIxNVYRMJell4CZcdTAwMDXVu6bqMcIhXHUwMDFmu/d7x3pcbpG72VTvYPpjoFx1MDAwZSzl6oxusC3DSFx1MDAxYfOmXHUwMDEyQFfP9Fx1MDAwZopcdTAwMThh17eeLEfvXFwl5SvPXHUwMDFmjMlM/lAug0SCo8J65lx1MDAxY2/3t06R6Fx1MDAxY8BG42brXHUwMDAzXFw1/I9q81x1MDAwN2NEXHUwMDAzWIJJd4lgpPRcZoGF/aWmaVx1MDAxMEMvSiFiSskgR8q1XHUwMDEyZG1cdTAwMTQymMpeXHUwMDFmn+zsideL9zuj9tK6sE9/bDfS/aNIU2Jcbvma/thZzJTeYXFmXHUwMDEyWPmXWMaTtVwiZqJcdOM4yUycXHUwMDAzyVxiT8zsLI3JXHUwMDFm5ooyk7JcdTAwMTnpOkOp8rpcdTAwMTbXmaWQXHUwMDEzXHUwMDA3XGIoXHUwMDFkS7jhqyenXHUwMDEyXHUwMDE4XFyMnFx1MDAxYWbXXGbWyk4zTPwkO1xyXHUwMDA0LE9PMGFcdTAwMTEntI1wXGKQXHUwMDE0rHh4c/zs9smja183ru5Ojp73jWtcdTAwMTI0q01PhCtVo2Lc34v8QMQ1oMhhPKYuXHUwMDEz4kSfND3DXHUwMDFhnExcdTAwMTiMXHUwMDE0XHUwMDBlU02OO6dDveMq5FRcdTAwMTaArkDtyvHKx0n/ljx8Xlx1MDAwN96xW/NZv+18st1cbkY8kmRcdTAwMDFcdTAwMWQyjpVZ4ax4wJP+0lx1MDAxNadcdTAwMTVcdTAwMTVIZGBd+WJ0knCWzitcdTAwMDRPwzyFV6hcdTAwMDQq5GGr8MeqXHUwMDEz9Fx1MDAwMPAt/Mc1XHUwMDA018ouMyz0JLskxSzPMVhmptCgQFxicVxuOSusende//LkZGf39uiqVoeg3Ttv+8e/k2RwkZQxXHUwMDA1krOpnDGBQmOccrGqIIgypnHO8Vx1MDAxOJOMJY1cdTAwMDVcdTAwMWRPZY/CXCJcdTAwMDRcdTAwMTX/XHUwMDEwsVYtXHUwMDE0XHUwMDEwYonm0MLyoKRcdTAwMTRngpJcdTAwMTPJkVx1MDAwNKQ4XHUwMDFmyGOhO/unXHKf1M97bbttXl1cdTAwMWZUvZAhqFx1MDAwNlx1MDAwNaWEXHQ+XHUwMDE5mlx1MDAxM00uI7ubVcoomt1ccrP8gvLEq6wlNP++3Xpr2O32XHUwMDE2Mz6fejY4erg74uOuz3JD8/RcdTAwMGWr50IpK5KlM0x5XHUwMDBmXHUwMDAwwDlcXKj8Ua6oXHUwMDBipaxCltJQppElKM1yYnMsXHUwMDAwXHUwMDEwfFx1MDAxNTW/6vhQl4Hurzc2n2HlpzPHoYBcdTAwMGL4TSiborCQiOE5XHUwMDEyYW7t5NW8QPzItnuNeqv/dnyB33+vuvFcIsE5XHUwMDAxqZkwXCKVT1xuVqxspVx1MDAwMnRKwuhFrrve/iDfL8+O/Ju9k7bVMPZcdTAwMGZcdTAwMDS+P2uvkrTSO6xcdTAwMWVpIZpZgFGBP8CcUFA8xZU/zFx1MDAxNVUjXHUwMDE192eoXHUwMDExpVx1MDAxYV9xOrlY2C9cdFx1MDAxMpJSuM5s8lx1MDAxMIFwXHUwMDBlXHUwMDA0LsZYw3BcdTAwMWFo41x1MDAwM7py3pph+zOi/kjM8uyFWKazKFx1MDAxOEZcdTAwMDBcdTAwMTFQ3Fl8RkivfaKzXHUwMDFh3vGI34JXd82b/d9cdTAwMTlfkdlBP9Mog1x1MDAxNOGpJVx1MDAwNsroaVx1MDAwYkf8Lf1cdTAwMTFcdTAwMDCaXHUwMDE28XNccipdXHUwMDFh0/WR4il9R1igsPeoXHUwMDBmOKmHXGJcdTAwMTBlXHUwMDEwMV1fOXRcdTAwMTbP6PpcdTAwMTXbu7o/OFx1MDAwMSe39nZw+eRcdTAwMWScXs63WkxIXHRji7NcIp6BIDvBLJByJOZYXHUwMDE3mf7O6XBv+m63u9XWg2b794NewEzQh1x1MDAwZVx1MDAxM4aMrDTJTCmfXHUwMDA2fUqAxCRcdTAwMDJUKcl6k8xzXHUwMDAzcTG62Td1I0lcdTAwMWJrYJpcdTAwMTl2epJphlx1MDAxMpYnXHUwMDE5XG4zSVx1MDAwNlwiyKOca2Gtc+y3k8tcdTAwMTf48Irk+71OwFx1MDAxYjx9LpVZRkvSNzpb34CGXGKcjIRcIq9cdTAwMTAqfWNkXCJEKUE0XGKJR5OlXHUwMDExXHKZVjWcsohcciNcdTAwMTLSUWVcYuU2QPrdzsOWj/pta5/dP+3hXHUwMDA3ez5CkYrd4/dZVeDCM0vzkGEogUCgePyf/ta/nVJcbkCcZkJcXPlRy4D4XGZGSYF5SvxcdTAwMTKuhyFcdTAwMDCtmVDmXHUwMDA14mKEUnfdYM2EMsMmT1x1MDAxMspQwkVcYiUn56ZAiOZSujP60NxvdY1cdTAwMWYt1Kyf39qn/aB5U/FaJdOYXHUwMDEwJKVYSTHXplLf1ShWXCLMJcOYraBamc4xw1x1MDAxMsZcdTAwMWU7O3uxrf7lNjk6291BXHUwMDFl+Vx1MDAxMOk5t1x1MDAxMntcXFx1MDAxMGF8PbVQxrM3XHUwMDAzIE64ilx1MDAwN+fINNvPp/a2d3x0dF4zOvt35lPt8sWpei2Ua5hcdTAwMTE0UYn/XHUwMDE42H9ccirVXzhgX7RcdTAwMTgqiFRTQcSai6E7XHI9eDyy2s9cdTAwMTdcdTAwMTf711x1MDAwZl3y2q5jP1x1MDAxZOPF8soreuwsry+9w3lcdTAwMTRS4DCHumqvj+akq7lcdTAwMDBcdTAwMTBcdFx1MDAwNouHNPnDXFzZXCIrytRGTjW2XHUwMDA0bVxcSpVcdTAwMTVcYkokoGtdXHUwMDAxXVx1MDAwMoaL+Xzrr7LO4I9lV1lcdMkmP4wogpTC4jt0asfXzkO7Z+yC163vV/XWNdjln5WvXHUwMDBmQY1yXHRTNjVTJrRVr1x1MDAwYi1XZoWIXHUwMDAxiClfRVxuL4+4LpqH6PFwz3Vfnlxm9/Ni79Opi93F+XDpj53Fh+lcdTAwMWRWj1x1MDAwZrHIXFw8ijBcdTAwMDVcXMGmeFx1MDAxOSl/lKuqnSxTOznRhFgxXHUwMDE5XHUwMDE2q98qXHUwMDE2RGqq1rxVdc1cXPi76rczSKV0/TYz84hpls5cdTAwMTGBJZtrb3jt7HnLe39/dPmLrd95dYs9YiND59aSVZ/tgEpGNSogSFnmR2G4LUjmXHUwMDFm84FcdNZJ2W2rXHUwMDAwpejbXHUwMDE0/SGiXGaCSM5D1TNcdTAwMWW59Cdr37dcdTAwMGbPXHUwMDFmxPfDmjh8faa017r/sbRMXG6lXHUwMDAwr6/sXHUwMDE2blx1MDAxOH9cdTAwMWbPnSdthFx1MDAxOPvCyFx1MDAwNHTMVpBjIcY2yY+bh7FcdTAwMTdJ270+XHUwMDEwJtdcdTAwMTJcZlx1MDAwNjWNfrOPP1FcdTAwMDAkmPB5zvvJn+Zq2lx1MDAwMlxuNFxmXHUwMDA1Y1x1MDAwMmMsMJw0XHUwMDA3QoOYhVx1MDAwYiZouFtyNTaBizBcdTAwMDWFZbhcdTAwMWSR8OSBXHUwMDAx8cJcdTAwMGWoQYSEomGGpVx1MDAwMvykvVAuNCfhSq/57UUkZNn6hGCiVH2iXHUwMDFiRnU1yzEs50k1xibj1/lVXHUwMDA3XHUwMDA1yCXS1WYvlHJcdTAwMGJoTKrRXHUwMDEzMFxc8IeT5yGFY6F7USSiodCLYThcdTAwMWNGQeTwhpHp2jRcdTAwMWQjlmn8NfRusO3atlx1MDAxNahcdTAwMDE4dy0nmLwjeqPvoZ61TX1Kb9WTk22TXG7phU9cdTAwMWO3zvFvXHUwMDFiMWSjP0a///k19e6tTDxFrZNQilx1MDAxZvcl+f/cplx1MDAwNKHszJZEUir9wsUzW/lMVFFTwjV1V9pcdTAwMGVMisP1zFxmQ45BaFNXYkaksmScyF9cdTAwMWaeslSGKFx0XHUwMDE5XHUwMDAyXHUwMDEw8TCyXHUwMDAyaOq4XGbVICVgskTOa1x1MDAxMTtCldqW8vOXbUeApiw9UapcdTAwMDEg41xckZ9I3DQwI0IjXHUwMDAyRJ5jvv3IkiW/aDgmXHUwMDBilzzccqIgxaREdFpcdTAwMTaENUSHO1x1MDAwZqek+VvZrEzwhp8p2M5pszKTXHUwMDBmXHS+nNzwhChnhOHiqcGjz7u911Zw8456jkktv9WA9duKWywsNJZusZQnpFx0wfLPR1gsXHUwMDEwimWO3ZxYvtFSPlx1MDAwZVx1MDAxMFwiZM1lsVx1MDAwNVx1MDAwMpbcQGhVXHUwMDAx1mqPY1x1MDAxNJSBeUrVS1xusP7n/DOyUKbxr9RYK5G6mi9cdTAwMWazcLSVlKyct4SzXHUwMDE3okjCwpNw5ti1kj/7XHUwMDE1NT1UxV2/llx1MDAxMidXqlx1MDAwZk6skJpiWIakcth5cqf2Mk1cdTAwMTBcdTAwMTOaXHUwMDE4nLhcdTAwMWFcdTAwMTGPiD2QODOjUVxuOFx1MDAwZuXkTFwiknagXHUwMDA1XHUwMDA2UGBaJlVT5dArn87G3Fx1MDAxNFxiiVQ2XHUwMDFhcCYoJ3FcYj1yU5SXMtixkO8x/X0jrkwkhZ9pXGbN6b7k1jd5zuJcdTAwMWWoaF1IJIpnc9+E3fQ+3G6999yRXHUwMDA3dv2cg+1SlmSdp6lRXHJcdTAwMDCkQszpbC5ccjclrGg5W9FcdTAwMDNcYjFV1mE1S0fzPILT21OvfaVcdTAwMDb70rm+wVcnwdbxoZ3uXHUwMDExzFPIXFz6Y2dcdTAwMTUy0zss7r4oJlxy/cd5dlx1MDAwMeYqY1YskdyJMJX+4FhKguY4ai1/mCu6sEe56pmayFXYXFyBo1x1MDAxM1x1MDAxMMRcZofnXHUwMDExrfPgm1x1MDAxMlx1MDAxMFxczINe/7GGM3gj71jDL0Pl3dQ97zJQ4zZyStTUWMbw5eOx2nyzzPda9kl8X4a6XHUwMDFiKolcdTAwMTlOzF8/v/z8P1xiXCJcdTAwMWT6In0=

StopReset00:00:07.21Start00:00:00.00HeaderFooterStart00:00:00.00StopwatchStopwatch(started)Reset

### Custom widgets[¶](#custom-widgets "Permanent link")

We need a `Stopwatch` widget composed of the following *child* widgets:

* A "Start" button
* A "Stop" button
* A "Reset" button
* A time display

Let's add those to the app.
Just a skeleton for now, we will add the rest of the features as we go.

stopwatch02.py

```
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay("00:00:00.00")

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

We've imported two new widgets in this code: [`Button`](../widgets/button/) for the buttons and [`Digits`](../widgets/digits/) for the time display.
Additionally, we've imported [`HorizontalGroup`](../api/containers/#textual.containers.HorizontalGroup "            HorizontalGroup") and [`VerticalScroll`](../api/containers/#textual.containers.VerticalScroll "            VerticalScroll") from `textual.containers` (as the name of the module suggests, *containers* are widgets which contain other widgets).
We will use these container widgets to define the general layout of our interface.

The `TimeDisplay` is currently very simple, all it does is extend `Digits` without adding any new features. We will flesh this out later.

The `Stopwatch` widget class extends the `HorizontalGroup` container class, which will arrange its children into a horizontal row. The Stopwatch's `compose()` adds those children, which correspond to the components from the sketch above.

Coordinating widgets

If you are building custom widgets of your own, be sure to see guide on [coordinating widgets](../guide/widgets/#coordinating-widgets).

#### The buttons[¶](#the-buttons "Permanent link")

The Button constructor takes a label to be displayed in the button (`"Start"`, `"Stop"`, or `"Reset"`). Additionally, some of the buttons set the following parameters:

* `id` is an identifier we can use to tell the buttons apart in code and apply styles. More on that later.
* `variant` is a string which selects a default style. The "success" variant makes the button green, and the "error" variant makes it red.

### Composing the widgets[¶](#composing-the-widgets "Permanent link")

The new line in `StopwatchApp.compose()` yields a single `VerticalScroll` which will scroll if the contents don't quite fit. This widget also takes care of key bindings required for scrolling, like `Up`, `Down`, `Page Down`, `Page Up`, `Home`, `End`, etc.

When widgets contain other widgets (like `VerticalScroll`) they will typically accept their child widgets as positional arguments.
So the line `yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())` creates a `VerticalScroll` containing three `Stopwatch` widgets.

### The unstyled app[¶](#the-unstyled-app "Permanent link")

Let's see what happens when we run `stopwatch02.py`.

stopwatch02.py

⭘StopwatchApp
▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮
 Start  Stop  Reset │ ││ │ : │ ││ │ : │ ││ │ │ ││ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯
▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮
 Start  Stop  Reset │ ││ │ : │ ││ │ : │ ││ │ │ ││ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯
▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮
 Start  Stop  Reset │ ││ │ : │ ││ │ : │ ││ │ │ ││ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯

 d Toggle dark mode ▏^p palette

The elements of the stopwatch application are there, but it doesn't look much like the sketch. This is because we have yet to apply any *styles* to our new widgets.

## Writing Textual CSS[¶](#writing-textual-css "Permanent link")

Every widget has a `styles` object with a number of attributes that impact how the widget will appear. Here's how you might set white text and a blue background for a widget:

```
self.styles.background = "blue"
self.styles.color = "white"
```

While it's possible to set all styles for an app this way, it is rarely necessary. Textual has support for CSS (Cascading Style Sheets), a technology used by web browsers. CSS files are data files loaded by your app which contain information about styles to apply to your widgets.

Info

The dialect of CSS used in Textual is greatly simplified over web based CSS and easier to learn.

CSS makes it easy to iterate on the design of your app and enables [live-editing](../guide/devtools/#live-editing) — you can edit CSS and see the changes without restarting the app!

Let's add a CSS file to our application.

stopwatch03.py

```
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay("00:00:00.00")

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    CSS_PATH = "stopwatch03.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

Adding the `CSS_PATH` class variable tells Textual to load the following file when the app starts:

stopwatch03.tcss

```
Stopwatch {
    background: $boost;
    height: 5;
    margin: 1;
    min-width: 50;
    padding: 1;
}

TimeDisplay {
    text-align: center;
    color: $foreground-muted;
    height: 3;
}

Button {
    width: 16;
}

#start {
    dock: left;
}

#stop {
    dock: left;
    display: none;
}

#reset {
    dock: right;
}
```

If we run the app now, it will look *very* different.

stopwatch03.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

 d Toggle dark mode ▏^p palette

This app looks much more like our sketch. Let's look at how Textual uses `stopwatch03.tcss` to apply styles.

### CSS basics[¶](#css-basics "Permanent link")

CSS files contain a number of *declaration blocks*. Here's the first such block from `stopwatch03.tcss` again:

```
Stopwatch {
    background: $boost;
    height: 5;
    margin: 1;
    min-width: 50;
    padding: 1;
}
```

The first line tells Textual that the styles should apply to the `Stopwatch` widget. The lines between the curly brackets contain the styles themselves.

Here's how this CSS code changes how the `Stopwatch` widget is displayed.

eyJ2ZXJzaW9uIjoiMSIsImVuY29kaW5nIjoiYnN0cmluZyIsImNvbXByZXNzZWQiOnRydWUsImVuY29kZWQiOiJ4nO1cXGlT20pcdTAwMTb9nl/hYuZj3Ol9SdXUXHUwMDE0mLCEsIUlycx7lVx1MDAxMpKwXHUwMDE1ZMuxZFx1MDAxNr/Kf58rQazd2MZcdTAwMDYz9VRcdTAwMTRcdTAwMTi1lqu+5/Q993bLf71pNNaiu7679r6x5t7alu85XHUwMDAz62btbbz/2lx1MDAxZIRe0IMmmvxcdTAwMWZcdTAwMDbDgZ1cdTAwMWPZiaJ++P7du641uHKjvm/ZLrr2wqHlh9HQ8Vx1MDAwMmRcdTAwMDfdd17kdsN/x79cdTAwMGasrvuvftB1olx1MDAwMUpv0nRcdTAwMWQvXG5cdTAwMDb393J9t+v2olx1MDAxMK7+X/i/0fgr+Z2xbuDakdVr+25yQtKUXHUwMDFhKDUt7j1cYnqJsUxcdTAwMWLKJNVkfIBcdTAwMTduwu1cIteB1ksw2U1b4l1rp+fnV527b8cnrfbt94D7XHUwMDFi3uczkt710vP9k+jOT6xcblx1MDAwM3iYtC2MXHUwMDA2wZX7xXOiXHUwMDBltJLC/rqzXHUwMDA2wbDd6blhmDsn6Fu2XHUwMDE33cWPgMc773vgfSPdc1x1MDAxYvvHMIQ1M5ozJcYt8amUcyR1Zue9Ja3Ah55cdTAwMDdL/oGTLbXlwrKv2mBQz0mPsV2HO1Z6zM3D81x0KZFSiuXu2nG9dieKn1x1MDAwNGOkXHUwMDA1XHUwMDExkmbu7ia9ToRmUnKJ06eN79nfdVx1MDAxMlx1MDAwMPyZ7Zme89AzvaHvp2bGXHJcdTAwMWaKoMlcdTAwMDIn41Duj1pHN44z3Fx1MDAxMteYbOtmv+tvjVx1MDAxZieHMmswXGJu1sYtv1x1MDAxZT6lXHUwMDE2XHL7jnVcdTAwMGZcdTAwMWRcIiU2WmAhXHUwMDE11eN23+tdXHUwMDE1jfVcdTAwMDP7KkVbsvfX2zlQrjNAKKCcXHUwMDFiXGZcdTAwMDBQxkyN8rsvx1x1MDAxZlpmt7l7sVx1MDAxZH36XHUwMDFlXHUwMDA1m+vfv929JMpcdTAwMDEvj8CcYYaUMErmMJXAXFxiZLhghD5cculcdTAwMWPbWKgy0onEZYBLWcJ1XGZcYqYwXHUwMDExz4LrT+vOZcft2ups+1x1MDAwN93fOT883j2+rcZ15N5GL1xi6+T2XHUwMDE1iFaE1CFagT9h5FJ8akRP7o48ojuW3Vx1MDAxOVx1MDAwZdxcdTAwMTXAtOCIVmNaU8SfjuloYPXCvjVcdTAwMDBAVYzgplxma8pKsNaEY8IlN1x1MDAwYoN1NfI0JopzXHUwMDA2XHUwMDAxxcyAvNTDQS868UZxJ1Oc27tldT3/LuekXHUwMDA0ktA/J5E1iLI9XHUwMDE4unDL+Fx1MDAxYUTlXHUwMDBlXve9dozZNVx1MDAxYlx1MDAxZcJcdTAwMWTk4Fx1MDAxY3mgasZcdTAwMDd0PcfJjuA2WGDBNVx1MDAwN7vTjLzBwGt7Pcs/zVx1MDAxOTh/1JC4NmpcdTAwMDA8qVx1MDAxNJRjNTXJLs9bR82D/Vx1MDAxZnZcdTAwMTieXvMvrattdui9LMnUY1x1MDAxY+NGIaNAbpiSPFJcdTAwMDJRSvPkWzTJiGCIXHUwMDE0mTymXHUwMDFiXHUwMDEzqKDbXHUwMDFlWCdcdTAwMDWEXHUwMDEyLtXiSDcplvxs/Tw7bNODjf6BXGZcdTAwMGZYf32fd9ZfVSxcdTAwMTGM1eFcXCjCmOQzxJLJ3bGaMFx1MDAxN1x1MDAwNNfBXFxcdTAwMTOkXGIvwGzRMKeqjO6KYIKxXHUwMDExhDC6OO3/SDDheFx1MDAwNug9LZhg/D75QfmOXFx6SHlkVC6GlKyZ81x1MDAwN1x1MDAxNsNqxZvkXFxRo9X06VxiiUbHwaXeXHUwMDEyx9d476K5c9lum9FqpyNcdTAwMTJYVZlzS4qUNE/PRury7upsRJeYJsBcYmJohoPLjCBk3TlmXHUwMDAz22/rI4b90Z41+mzvT1x1MDAxNUHeTrrsK0re61wik8a6jijGKEO1Znp6okzs5lx1MDAxNc1yXHUwMDE0q6GKXHUwMDA2/bVcdTAwMDCqTFxmTFVsqYhLRIPWXHUwMDEykv8/xqXPbug+b5LzyHhejEj3XHUwMDA2zsUurmrDkCaKMqxcdJ6aXba5acqbj6PNnVx1MDAxZGNv9Jtfty82/VVnl2FcdTAwMDblKXTPLYPMMlx1MDAwNZ+syGbKtV5cbj4gYpFBaHVoJVx1MDAxYTGLwmpi6TmJXHUwMDE1XHUwMDA1/TpW5Vx1MDAxZaRIod/GTCTRfYisYpFcdTAwMTF1LDKGXG4lKZ9ezIU6tH7Y/fObs30pdLBcdTAwMWZcdTAwMWVccjtm5VlEXGZSxVpAQiRjXHUwMDEwgU4gT5xHmUgmjLjGPDdVMyZcdTAwMTU3SFx1MDAwYpFv/M0uzDCnRlxuNVx1MDAwM71SlfVcdTAwMWJcdTAwMTf0Yc+vWVk3n4rK9KI1iDa8nuP12sVT3J5T0+JbYdRcbrpdL1x1MDAwMjOOXHUwMDAyr1x1MDAxN1x1MDAxNY9IrrtcdTAwMWVjveNaJebAlbNtRVL04yvm5W76qZGiJvln/PnPt5VHN8uOTXZnfJpe4k3278xcdTAwMTRcdTAwMTZEXHUwMDE2945cdTAwMGJ9XHUwMDFjc1x1MDAwZVx1MDAxNJ9+XHUwMDEyNNjb/EG2etf+9o9j94BcdTAwMGbZXHUwMDA3vi9Xn8JcdTAwMTKp4pzj/VxmqkHw/MulMEFwXHUwMDAzrFx1MDAxNIa7S1xuv1N3pFTGSFx1MDAxMlx1MDAwM4iQ4H2IjCVcdTAwMTXKXHUwMDE4xEqhZyq1/83n5+NzvZPjrejeXHUwMDE5qZ1Ih1xuZoO2q2W2XHUwMDExJp5Mz1x1MDAxND9cdTAwMWaj9lx1MDAwNiNcdTAwMWJH+ESwy+1u6+Y/ncNR3/+48tRcdTAwMDZcdTAwMDZcdTAwMGLMXGYuRWcuXHUwMDExlpLjZZbwKYabK11ZwIemglnjSifXXHUwMDE0XHUwMDAw8vJcXJ5rNm0luJxrWyiRyy5NTvvtzFx1MDAwNTGXitpJXHSipJEwWkwvq+Uu3zsyh7fru4e7QeeL+DB0jtXqXHUwMDEzVyFVZEhcdTAwMTKTXHUwMDA1RphcdTAwMTZWXHUwMDBmLZy4ulxcX0qZW2IsXHUwMDAxLa20kS+upv9mbPnoXG5fXHUwMDE2zpuKqlx1MDAxM+c0uObFveNcdTAwMDUpkFx1MDAwNzKq9fRz5XpcdTAwMDN3j/btT9s3XHUwMDE3n4eR/rBtt1uXXHUwMDBi5qtjhVx1MDAxZHehhKVKIa6q8mAqXHUwMDEwK+Soi6/VUiSK0TxdUshcZsJJ0sRNsqW+eGCwwdhcdTAwMTBN8PMswFx1MDAxYfV1Z7RPvu58O1xuNvpdtqPWeVrkzKGuODfxdtJ1N7+FV2fOQXvnzmtcdTAwMWXuaOc6PO21XHUwMDE2Oucxy/gykU11VVmKa4lcdTAwMDTeoVxcSZmpOD3GpD1ztH973lx1MDAxYlx1MDAxZFx1MDAwN1tcdTAwMTY+3W3tnUaOs/pMMlx1MDAxYVx1MDAxOVMxXHUwMDFmXHUwMDBmXGJFy5asRFat7SqLVCmwoYw/05LFJzDmcWRcdTAwMTOuNGczIDtcdTAwMDXQPNXfTjDwRnF91m/41l0wrJlgqalcdTAwMDP77mWeOIupXHUwMDAyl42aSN/aYlx1MDAxMnRnXHUwMDFkf6VcdTAwMTJcdTAwMWNcdTAwMGJNplx1MDAwZoSTvb6iwpVcdTAwMWKGaHHRTHKqXHUwMDExyFx1MDAxMEKZXHUwMDAwclPOl8hhXCKRllx1MDAxNFBccsZcdTAwMDDCVVxu7kz6yVxihERcdTAwMDKySGtwSibbTFclXHUwMDBiaJJslpnNRata+EPFXFwzM1x1MDAwNVWbMezhpZHdKcRWwmZ7XHUwMDE4W9kkiEOPXHUwMDE4JrHmMZS1zlx1MDAxY9W2+snIjZhhXFxcdTAwMTCBwftClFx1MDAxZT0np59sXHUwMDEyQUxjqZigQihcdTAwMDXAqrZIYKyEhFxcimNOy+54VWW0WmTHW7NcZupcdTAwMTlFfq0sMfVcdTAwMGLOMSdEsVx1MDAxOfLxw+DO4k54ff1ldHeuw7NbbM72Vn1Yo0IjTngpXHUwMDFk58QgoYtLUVx1MDAxNz6gVa1cdTAwMTEsi1x1MDAxMiaJxmyRazFej9x+mighXHLb9f1G11x1MDAxYYAsWFx1MDAwNUGSN2g+MVwiMolegbWUKqownaH8PdnbK8paRlx1MDAxOeKCK+CEXHUwMDAxksr0ce+5S5ApTlx1MDAxZi/8XVx1MDAxMYyIVFxuXHUwMDEzXHUwMDA16TdE81xuLcI5wsVcdTAwMWH9mNLUyDjZmGVcdTAwMWTIypbW6lwi/uSIkFx1MDAxNSFcdTAwMThRKiBcdTAwMDVUgsVcdTAwMDE9M3c7XHUwMDBl+Vxu3aeOS1x1MDAxNlx1MDAxZnGsNYZwJjVcdTAwMDX8UJa+XHIyNoUhSVx1MDAxNNFcdTAwMTW2vCbRUYvgeGtmwLsgscFVffGfU1x1MDAxMtdcdTAwMTPN9Fx1MDAwYj+DT/3t06/d1sneh83RlzY3gm0uupq4+IWfXFwhSD1UbuI9XHUwMDE5skDQXHUwMDEyTJb84k06bTpcdTAwMWWjMmsgxiVcdTAwMTCl43l38zxqY1lcdTAwMGKa01x1MDAwNXDpczyT2uhbTjxcdTAwMWH90bOSLmpcXFxmoyjoVa+Ly1x1MDAxNGieZ13cIzbOp0iMqZ+Rh5QyjjczvFQ3XHUwMDE5XHUwMDEyK0ptjTWIXHUwMDBlI0g8y22yq3DvJYlGy13WTeM8XHUwMDFlayZULHziZVx1MDAxMGWySzBcdTAwMTGyXGKBQVx1MDAxOUllZEX5XHUwMDEz0ktqlHjR2lxi5UYuYr1NnVx1MDAxNphcdTAwMWM68rJcdTAwMDRzoaRkQlx1MDAwYkY1XHUwMDE1qVvHYoBgXHUwMDA0fVx1MDAxZft2PmUy+fs18taA3OVKa2ygg1x1MDAxNElfXHUwMDBiXHUwMDFlXHUwMDFiXHUwMDAzQZvGqVwieJFRzMTrLos060GdNJfwvCClQln9bI2iWlxiQXG6mu2x4cy/utz+aX8ynYNd7Xe3xGZw5lxmVn0441qh4mqEZCBjXHUwMDE0SUrwUpfSXHUwMDEzOZVS0VhcdTAwMTlccu5/nlx1MDAxN7q+hV/7srP58/bC73V+3uy3XHUwMDA33Y81Xy8xh1Dh0NnPJ1RShzTs2CN/9Lyw8c+LIFxiq2dtnl2lTDJwPolCSP1SXHUwMDA2oWFw4Wz696EnY2FFKS2kQFLG31x1MDAwYsMwXHUwMDAxzFx1MDAxNTNcdTAwMTCOlvviv0RExyNcdTAwMDcxXHUwMDFhXCKpIFx1MDAxNStcdTAwMWGMRIWv/lx1MDAxOL+8aSBlXHUwMDAyXHUwMDEx+ULC5IkknVKYTI5cdTAwMTRcdTAwMDVhXCJcdTAwMTTTWihKuMBgXHUwMDFlz1x1MDAxY/a7YFx1MDAwMsExKWBPXHUwMDE2Jq928XEtoOKtOcZSnSh483DhNavfP4nA1WPPXHUwMDAwtjznYVBNn27t2nNvNipeTL5MtnhcXEp6OKa/m+Dv15tf/1x1MDAwM1x1MDAxY9s3yyJ9

Start00:00:00.00Reset5 lineshorizontal layout1 cell margin1 cell paddingaround buttonsbackground coloris $boost

* `background: $boost` sets the background color to `$boost`. The `$` prefix picks a pre-defined color from the builtin theme. There are other ways to specify colors such as `"blue"` or `rgb(20,46,210)`.
* `height: 5` sets the height of our widget to 5 lines of text.
* `margin: 1` sets a margin of 1 cell around the `Stopwatch` widget to create a little space between widgets in the list.
* `min-width: 50` sets the minimum width of our widget to 50 cells.
* `padding: 1` sets a padding of 1 cell around the child widgets.

Here's the rest of `stopwatch03.tcss` which contains further declaration blocks:

```
TimeDisplay {
    text-align: center;
    color: $foreground-muted;
    height: 3;
}

Button {
    width: 16;
}

#start {
    dock: left;
}

#stop {
    dock: left;
    display: none;
}

#reset {
    dock: right;
}
```

The `TimeDisplay` block aligns text to the center (`text-align:`), sets its color (`color:`), and sets its height (`height:`) to 3 lines.

The `Button` block sets the width (`width:`) of buttons to 16 cells (character widths).

The last 3 blocks have a slightly different format. When the declaration begins with a `#` then the styles will be applied to widgets with a matching "id" attribute. We've set an ID on the `Button` widgets we yielded in `compose`. For instance the first button has `id="start"` which matches `#start` in the CSS.

The buttons have a `dock` style which aligns the widget to a given edge.
The start and stop buttons are docked to the left edge, while the reset button is docked to the right edge.

You may have noticed that the stop button (`#stop` in the CSS) has `display: none;`. This tells Textual to not show the button. We do this because we don't want to display the stop button when the timer is *not* running. Similarly, we don't want to show the start button when the timer is running. We will cover how to manage such dynamic user interfaces in the next section.

### Dynamic CSS[¶](#dynamic-css "Permanent link")

We want our `Stopwatch` widget to have two states: a default state with a Start and Reset button; and a *started* state with a Stop button. When a stopwatch is started it should also have a green background to indicate it is currently active.

eyJ2ZXJzaW9uIjoiMSIsImVuY29kaW5nIjoiYnN0cmluZyIsImNvbXByZXNzZWQiOnRydWUsImVuY29kZWQiOiJ4nNVaa1PiSFx1MDAxNP3ur7CYr5rp98OqrS1fOO4oXCLq6ri1ZYWkIZFAMFx0XHUwMDAzOOV/305wJYFEXHUwMDEwXHUwMDExXHUwMDE5Synp7vS96b6nz+nb/Wtjc7NcdTAwMTRccruqtLNZUlx1MDAwM8v0XFw7MPulrbj8p1xuQtfv6CqUfFx1MDAwZv1eYCUtnSjqhjtfv7bNoKWirmdayvjphj3TXHUwMDBio57t+oblt7+6kWqHf8afXHUwMDE1s63+6PptO1xujLGRbWW7kVx1MDAxZoxsKU+1VSdcbnXv/+jvm5u/ks+Ud4GyXCKz0/RU8kBSNXZcdTAwMTBTNlla8TuJs1x1MDAxMENcdTAwMDExxlx1MDAwMr20cMNcdTAwMDNtL1K2rm5on9W4Ji4qoW23o/reoSjzk6FPh+JQXHUwMDBl62OzXHLX8y6ioZe4XHUwMDE1+vptxnVhXHUwMDE0+C117dqRXHUwMDEz254oL3oq8HtNp6PCMPOM3zUtN1x1MDAxYcZlXHUwMDAwvJSOxmBnc1xcMohniFx1MDAwMlx1MDAwM0GJ9GtcbojoS138NELSoIhiXHRYqmbk0b7v6SnQXHUwMDFlfVx1MDAwMcnP2Ke6abWa2rGOPW5DgFx1MDAwNShcdTAwMWa36T+/J2XIwJJQnDbtKLfpRCPvXHJcdTAwMGVcdTAwMDVP2VbJ2ENcdTAwMDRcdTAwMDRHXHUwMDEwkfHUxFx1MDAxNrvHdlx1MDAxMlx1MDAwN/9Ojp5jXHUwMDA23edRKoXxl5S3saOHk0GUXHUwMDBlpNT87pFcdTAwMTCE/UFj96T5sCtxXHUwMDEz/+Wdf3/pK1x1MDAxM3VmXHUwMDEw+P3SS83T839j13pd21x1MDAxY0VcdTAwMTJkXGZxyKCk+u+l3nM7LV3Z6XneuMy3WuPgS0qftlx1MDAxNoh6wkFh1EtcdTAwMGUklZSLuaM+qNTR7vZcdL4/sitn1UrtR3hb21vzqGfAkFx1MDAwMFx0jFx1MDAwMJ6KekJcclx1MDAwMlx1MDAxOYD0vVHfMDV60HTU686ng52xqSiHUlxuXHUwMDAyQGqyVlx1MDAxMuWHu4d30VEzVJWWffvQOFx1MDAwNPBuu5dcdTAwMWblkVx1MDAxYUSpIN/K7zbTemteg5+HnYyfXHUwMDE5siBFsEFcYnKs10syN2peXHUwMDFm5SxqXHUwMDFj03J6gVpcdTAwMDfc0GLcMGbIZeAmXG7MTtg1XHUwMDAzXHUwMDFkqznYoTnYQXhcbjtSYqqdoWL52FlmXHUwMDFjjufb70RcdTAwMTfuY1x1MDAxMksgU1o22643zExZXHUwMDEyoNrTi8hPO2qGSltMVnGeabvruc04gEuWflx1MDAwN1x1MDAxNWRiO3K1rnpp0HZtO81cdTAwMTmWdsDUfVx1MDAwNsfzLPV+4Dbdjuldpv1bnKZQ6jUmaUpALUpcdTAwMDCZX5v1XHUwMDBlr1x1MDAwM+fS/SZJvyo6dXl601x1MDAxMt/Wm6VcYqVcdTAwMDaEnHHNxlNoo9JcdTAwMDBcdTAwMTJyyTL6aFx1MDAxMZZKfvKQhlxySIq0XHUwMDE51lx1MDAwYoEgOEebMY6JXlxiXHRbPvJeY63WXfPQbLdcdTAwMWQk78hjXHUwMDE5n4fSuyrQZsthrXyD68dakMhCXHUwMDE0SUxcdTAwMDSjLKUwZsHo9WFeU9pcIlruXHUwMDE1XHUwMDAySVNcdTAwMWFcdTAwMTV4MpiXTVtcdTAwMDRPY2iatqhcdTAwMDZcdTAwMWRcdTAwMTP4I7CzPqxcdTAwMDXATvJrZFx1MDAwN/TDyWtcdTAwMDZcdTAwMDNMklfazcU5jMvirVx1MDAxNlx1MDAxMZzogYfzi0bYP6uehFF9t7ZrXHUwMDFmPJRZ11xu67X1JjGGpcFFNoVcdTAwMTA/uc1cclx1MDAxZOlUvlx1MDAxM3VfLGVcdTAwMTPbnHeTJSZcdTAwMTHHXHUwMDA0xVxcolXvsS49//6x45fvavVqZ7/Svq5W9uvvYavfq9tZ3Jpv8Fxy3Eo5kzKlXHUwMDBlP4hbXHUwMDE5K1aoVCAuxVx1MDAxYsD9+iivKbUyQnLhXHKJISAj781cdTAwMWMuZy9IuVx1MDAxNrJcdTAwMWN/XHUwMDAwxpdcdTAwMTmB72PVmlxuVbRSPp1BRpN8OnJwcSalQFx1MDAxNGGNx0hcdTAwMTNcZr9cdTAwMDFrXHUwMDAz+O3+7j4kofqhRexpMPjR3f5MXCLFcyXqqeSMTjEpgsYyXHUwMDA0bCGVUsZcZs71ti5tIJOlXHUwMDE3dFwi6/N/nlx1MDAxZSMtcEBqXHUwMDExXFyJno1XXHUwMDFl+Fx1MDAwNuQtXHUwMDFllIyjoqDEXHUwMDE4MoTwXHUwMDFiUlx1MDAxNOft87NK1ynT/burRlx1MDAxN3lcdTAwMTXsW0frre6SRDqmlGTSXHUwMDEwSVTG26qJNOEyj47mTaJTXHUwMDBl9NKPwYrTXHUwMDExe41WebD7/Vie3J62L09cdTAwMDfgxqyU36/EfpduZ1x0vHyD6yfwaHHKX6+4klxuXCLnz528PsprKvCSlH8uwqGuWEJcdTAwMDJyXHUwMDE5XHUwMDEyXHUwMDBmaX2nXaFopYmTVUu8i8hcZlYr8WYw0nS+P3ZwcTYlpJBNIcNcdTAwMTJLXHUwMDFkb/NrvL9r29fSqdVOq4KU/dtcdTAwMDPn4LzZ/FxcuPG5Uv5cdTAwMTTg6VxylTCYpO9l01x1MDAxOVhbLOFPmdB2Kf6Ao7bXOOvCeri+8/f/dlx1MDAwNvXHq+F5w2pcdTAwMGWCo/dT4e/S7SyGzTe4flxmi3nhXHIsxiiIz3Hnh/zro7ymkI9cdTAwMGYnciGvXHRcdTAwMTZ+KLnOdyghpN5eM/BcdTAwMTH4Xlx1MDAxZm79rEOJXHUwMDE5JLXwoURcdTAwMTHcXGIovsNCMJGI0vlcdTAwMDXtzZk68Fx1MDAxYex+31x1MDAxOYKa1+Ku6Fx1MDAwNnTdXHUwMDA1LYlcdTAwMTMpOVlcdTAwMTQujUmVu3TAXHUwMDAxlFx1MDAwM7hpRiWAUckkXm3aXHUwMDA0QcRTm+pVXFxe6ZuR5eTjTeTjzVON6Fx1MDAxNbRlLsRkoZZ5kbybKiNnXHUwMDE2Qlx1MDAxNS1GXHUwMDE1RHqXKKVEb4BVs/5Ar1x1MDAxYSdcdTAwMDdu9fjspkrCI+ZcdTAwMDRrXHUwMDBmK6hcdTAwMTUqZtn7usmjnFx1MDAxOIxcIvyx5+tcdTAwMTLOhSwmXHUwMDEwkECI1e1cdTAwMTOJ5jLGqcSrRJbehil7czGEzWS0xTE26dZcYmtcdTAwMWLPKrRkdru6TVx1MDAxNDs3Qp6eXHUwMDFj135+/XHXpZ+u6u9cdTAwMTXfZNp4xm9cZlx1MDAxNFx1MDAxNU/Nr6eNp/9cdTAwMDDD6SGzIn0=

Stop00:00:00.00ResetStart00:00:00.00StopwatchStarted Stopwatch

We can accomplish this with a CSS *class*. Not to be confused with a Python class, a CSS class is like a tag you can add to a widget to modify its styles. A widget may have any number of CSS classes, which may be added and removed to change its appearance.

Here's the new CSS:

stopwatch04.tcss

```
Stopwatch {
    background: $boost;
    height: 5;
    margin: 1;
    min-width: 50;
    padding: 1;
}

TimeDisplay {
    text-align: center;
    color: $foreground-muted;
    height: 3;
}

Button {
    width: 16;
}

#start {
    dock: left;
}

#stop {
    dock: left;
    display: none;
}

#reset {
    dock: right;
}

.started {
    background: $success-muted;
    color: $text;
}

.started TimeDisplay {
    color: $foreground;
}

.started #start {
    display: none
}

.started #stop {
    display: block
}

.started #reset {
    visibility: hidden
}
```

These new rules are prefixed with `.started`. The `.` indicates that `.started` refers to a CSS class called "started". The new styles will be applied only to widgets that have this CSS class.

Some of the new styles have more than one selector separated by a space. The space indicates that the rule should match the second selector if it is a child of the first. Let's look at one of these styles:

```
.started #start {
    display: none
}
```

The `.started` selector matches any widget with a `"started"` CSS class.
While `#start` matches a widget with an ID of `"start"`.
Combining the two selectors with a space (`.started #start`) creates a new selector that will match the start button *only* if it is also inside a container with a CSS class of "started".

As before, the `display: none` rule will cause any matching widgets to be hidden from view.

If we were to write this in English, it would be something like: "Hide the start button if the widget is already started".

### Manipulating classes[¶](#manipulating-classes "Permanent link")

Modifying a widget's CSS classes is a convenient way to update visuals without introducing a lot of messy display related code.

You can add and remove CSS classes with the [add\_class()](../api/dom_node/#textual.dom.DOMNode.add_class "            add_class") and [remove\_class()](../api/dom_node/#textual.dom.DOMNode.remove_class "            remove_class") methods.
We will use these methods to connect the started state to the Start / Stop buttons.

The following code will start or stop the stopwatches in response to clicking a button:

stopwatch04.py

```
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Event handler called when a button is pressed."""
        if event.button.id == "start":
            self.add_class("started")
        elif event.button.id == "stop":
            self.remove_class("started")

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay("00:00:00.00")

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    CSS_PATH = "stopwatch04.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

The `on_button_pressed` method is an *event handler*. Event handlers are methods called by Textual in response to an *event* such as a key press, mouse click, etc.
Event handlers begin with `on_` followed by the name of the event they will handle.
Hence `on_button_pressed` will handle the button pressed event.

See the guide on [message handlers](../guide/events/#message-handlers) for the details on how to write event handlers.

If you run `stopwatch04.py` now you will be able to toggle between the two states by clicking the first button:

stopwatch04.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮
 Stop │ ││ │ : │ ││ │ : │ ││ │ │ ││ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

 d Toggle dark mode ▏^p palette

When the button event handler adds or removes the `"started"` CSS class, Textual re-applies the CSS and updates the visuals.

## Reactive attributes[¶](#reactive-attributes "Permanent link")

A recurring theme in Textual is that you rarely need to explicitly update a widget's visuals.
It is possible: you can call [refresh()](../api/widget/#textual.widget.Widget.refresh "            refresh") to display new data.
However, Textual prefers to do this automatically via *reactive* attributes.

Reactive attributes work like any other attribute, such as those you might set in an `__init__` method, but allow Textual to detect when you assign to them, in addition to some other [*superpowers*](../guide/reactivity/).

To add a reactive attribute, import [reactive](../api/reactive/#textual.reactive.reactive "            reactive") and create an instance in your class scope.

Let's add reactives to our stopwatch to calculate and display the elapsed time.

stopwatch05.py

```
from time import monotonic

from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.reactive import reactive
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

    start_time = reactive(monotonic)
    time = reactive(0.0)

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""
        self.set_interval(1 / 60, self.update_time)

    def update_time(self) -> None:
        """Method to update the time to the current time."""
        self.time = monotonic() - self.start_time

    def watch_time(self, time: float) -> None:
        """Called when the time attribute changes."""
        minutes, seconds = divmod(time, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02,.0f}:{minutes:02.0f}:{seconds:05.2f}")

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Event handler called when a button is pressed."""
        if event.button.id == "start":
            self.add_class("started")
        elif event.button.id == "stop":
            self.remove_class("started")

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay()

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    CSS_PATH = "stopwatch04.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

We have added two reactive attributes to the `TimeDisplay` widget: `start_time` will contain the time the stopwatch was started (in seconds), and `time` will contain the time to be displayed in the `Stopwatch` widget.

Both attributes will be available on `self` as if you had assigned them in `__init__`.
If you write to either of these attributes the widget will update automatically.

Info

The `monotonic` function in this example is imported from the standard library `time` module.
It is similar to `time.time` but won't go backwards if the system clock is changed.

The first argument to `reactive` may be a default value for the attribute or a callable that returns a default value.
We set the default for `start_time` to the `monotonic` function which will be called to initialize the attribute with the current time when the `TimeDisplay` is added to the app.
The `time` attribute has a simple float as the default, so `self.time` will be initialized to `0`.

The `on_mount` method is an event handler called when the widget is first added to the application (or *mounted* in Textual terminology). In this method we call [set\_interval()](../api/message_pump/#textual.message_pump.MessagePump.set_interval "            set_interval") to create a timer which calls `self.update_time` sixty times a second. This `update_time` method calculates the time elapsed since the widget started and assigns it to `self.time` — which brings us to one of Reactive's super-powers.

If you implement a method that begins with `watch_` followed by the name of a reactive attribute, then the method will be called when the attribute is modified.
Such methods are known as *watch methods*.

Because `watch_time` watches the `time` attribute, when we update `self.time` 60 times a second we also implicitly call `watch_time` which converts the elapsed time to a string and updates the widget with a call to `self.update`.
Because this happens automatically, we don't need to pass in an initial argument to `TimeDisplay`.

The end result is that the `Stopwatch` widgets show the time elapsed since the widget was created:

stopwatch05.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╶─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ │ ─┤ │ │├─┤ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╶─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╶─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ │ ─┤ │ │├─┤ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╶─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╶─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ │ ─┤ │ │├─┤ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╶─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

 d Toggle dark mode ▏^p palette

We've seen how we can update widgets with a timer, but we still need to wire up the buttons so we can operate stopwatches independently.

### Wiring buttons[¶](#wiring-buttons "Permanent link")

We need to be able to start, stop, and reset each stopwatch independently. We can do this by adding a few more methods to the `TimeDisplay` class.

stopwatch06.py

```
from time import monotonic

from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.reactive import reactive
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

    start_time = reactive(monotonic)
    time = reactive(0.0)
    total = reactive(0.0)

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""
        self.update_timer = self.set_interval(1 / 60, self.update_time, pause=True)

    def update_time(self) -> None:
        """Method to update time to current."""
        self.time = self.total + (monotonic() - self.start_time)

    def watch_time(self, time: float) -> None:
        """Called when the time attribute changes."""
        minutes, seconds = divmod(time, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02,.0f}:{minutes:02.0f}:{seconds:05.2f}")

    def start(self) -> None:
        """Method to start (or resume) time updating."""
        self.start_time = monotonic()
        self.update_timer.resume()

    def stop(self) -> None:
        """Method to stop the time display updating."""
        self.update_timer.pause()
        self.total += monotonic() - self.start_time
        self.time = self.total

    def reset(self) -> None:
        """Method to reset the time display to zero."""
        self.total = 0
        self.time = 0

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Event handler called when a button is pressed."""
        button_id = event.button.id
        time_display = self.query_one(TimeDisplay)
        if button_id == "start":
            time_display.start()
            self.add_class("started")
        elif button_id == "stop":
            time_display.stop()
            self.remove_class("started")
        elif button_id == "reset":
            time_display.reset()

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay()

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    CSS_PATH = "stopwatch04.tcss"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Called to add widgets to the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch())

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

Here's a summary of the changes made to `TimeDisplay`.

* We've added a `total` reactive attribute to store the total time elapsed between clicking the start and stop buttons.
* The call to `set_interval` has grown a `pause=True` argument which starts the timer in pause mode (when a timer is paused it won't run until [resume()](../api/timer/#textual.timer.Timer.resume "            resume") is called). This is because we don't want the time to update until the user hits the start button.
* The `update_time` method now adds `total` to the current time to account for the time between any previous clicks of the start and stop buttons.
* We've stored the result of `set_interval` which returns a [Timer](textual.timer.Timer) object. We will use this to *resume* the timer when we start the Stopwatch.
* We've added `start()`, `stop()`, and `reset()` methods.

In addition, the `on_button_pressed` method on `Stopwatch` has grown some code to manage the time display when the user clicks a button. Let's look at that in detail:

```
    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Event handler called when a button is pressed."""
        button_id = event.button.id
        time_display = self.query_one(TimeDisplay)
        if button_id == "start":
            time_display.start()
            self.add_class("started")
        elif button_id == "stop":
            time_display.stop()
            self.remove_class("started")
        elif button_id == "reset":
            time_display.reset()
```

This code supplies missing features and makes our app useful. We've made the following changes.

* The first line retrieves `id` attribute of the button that was pressed. We can use this to decide what to do in response.
* The second line calls [`query_one`](../api/dom_node/#textual.dom.DOMNode.query_one "            query_one") to get a reference to the `TimeDisplay` widget.
* We call the method on `TimeDisplay` that matches the pressed button.
* We add the `"started"` class when the Stopwatch is started (`self.add_class("started")`), and remove it (`self.remove_class("started")`) when it is stopped. This will update the Stopwatch visuals via CSS.

If you run `stopwatch06.py` you will be able to use the stopwatches independently.

stopwatch06.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╴
 Stop │ ││ │ : │ ││ │ : │ │├─┤ ├─┤├─╮
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╴ ╷ ╷╶╮
 Stop │ ││ │ : │ ││ │ : │ │╰─╮ ╰─┤ │
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╶─╯•  ╵╶┴╴

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

 d Toggle dark mode ▏^p palette

The only remaining feature of the Stopwatch app left to implement is the ability to add and remove stopwatches.

## Dynamic widgets[¶](#dynamic-widgets "Permanent link")

The Stopwatch app creates widgets when it starts via the `compose` method. We will also need to create new widgets while the app is running, and remove widgets we no longer need. We can do this by calling [mount()](../api/widget/#textual.widget.Widget.mount "            mount") to add a widget, and [remove()](../api/widget/#textual.widget.Widget.remove "            remove") to remove a widget.

Let's use these methods to implement adding and removing stopwatches to our app.

stopwatch.py

```
from time import monotonic

from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.reactive import reactive
from textual.widgets import Button, Digits, Footer, Header

class TimeDisplay(Digits):
    """A widget to display elapsed time."""

    start_time = reactive(monotonic)
    time = reactive(0.0)
    total = reactive(0.0)

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""
        self.update_timer = self.set_interval(1 / 60, self.update_time, pause=True)

    def update_time(self) -> None:
        """Method to update time to current."""
        self.time = self.total + (monotonic() - self.start_time)

    def watch_time(self, time: float) -> None:
        """Called when the time attribute changes."""
        minutes, seconds = divmod(time, 60)
        hours, minutes = divmod(minutes, 60)
        self.update(f"{hours:02,.0f}:{minutes:02.0f}:{seconds:05.2f}")

    def start(self) -> None:
        """Method to start (or resume) time updating."""
        self.start_time = monotonic()
        self.update_timer.resume()

    def stop(self):
        """Method to stop the time display updating."""
        self.update_timer.pause()
        self.total += monotonic() - self.start_time
        self.time = self.total

    def reset(self):
        """Method to reset the time display to zero."""
        self.total = 0
        self.time = 0

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Event handler called when a button is pressed."""
        button_id = event.button.id
        time_display = self.query_one(TimeDisplay)
        if button_id == "start":
            time_display.start()
            self.add_class("started")
        elif button_id == "stop":
            time_display.stop()
            self.remove_class("started")
        elif button_id == "reset":
            time_display.reset()

    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield Button("Reset", id="reset")
        yield TimeDisplay()

class StopwatchApp(App):
    """A Textual app to manage stopwatches."""

    CSS_PATH = "stopwatch.tcss"

    BINDINGS = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ("a", "add_stopwatch", "Add"),
        ("r", "remove_stopwatch", "Remove"),
    ]

    def compose(self) -> ComposeResult:
        """Called to add widgets to the app."""
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), Stopwatch(), Stopwatch(), id="timers")

    def action_add_stopwatch(self) -> None:
        """An action to add a timer."""
        new_stopwatch = Stopwatch()
        self.query_one("#timers").mount(new_stopwatch)
        new_stopwatch.scroll_visible()

    def action_remove_stopwatch(self) -> None:
        """Called to remove a timer."""
        timers = self.query("Stopwatch")
        if timers:
            timers.last().remove()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

if __name__ == "__main__":
    app = StopwatchApp()
    app.run()
```

Here's a summary of the changes:

* The `VerticalScroll` object in `StopWatchApp` grew a `"timers"` ID.
* Added `action_add_stopwatch` to add a new stopwatch.
* Added `action_remove_stopwatch` to remove a stopwatch.
* Added keybindings for the actions.

The `action_add_stopwatch` method creates and mounts a new stopwatch. Note the call to [query\_one()](../api/dom_node/#textual.dom.DOMNode.query_one "            query_one") with a CSS selector of `"#timers"` which gets the timer's container via its ID.
Once mounted, the new Stopwatch will appear in the terminal. That last line in `action_add_stopwatch` calls [scroll\_visible()](../api/widget/#textual.widget.Widget.scroll_visible "            scroll_visible") which will scroll the container to make the new `Stopwatch` visible (if required).

The `action_remove_stopwatch` function calls [query()](../api/dom_node/#textual.dom.DOMNode.query "            query") with a CSS selector of `"Stopwatch"` which gets all the `Stopwatch` widgets.
If there are stopwatches then the action calls [last()](../api/query/#textual.css.query.DOMQuery.last "            last") to get the last stopwatch, and [remove()](../api/query/#textual.css.query.DOMQuery.remove "            remove") to remove it.

If you run `stopwatch.py` now you can add a new stopwatch with the `A` key and remove a stopwatch with `R`.

stopwatch.py

⭘StopwatchApp

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╷ ╷ ╷ ╷╶─╮
 Stop │ ││ │ : │ ││ │ : │ │╰─┤ ╰─┤┌─┘
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯  ╵•  ╵╰─╴

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁╰─╯╰─╯   ╰─╯╰─╯   ╰─╯╰─╯•╰─╯╰─╯▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╭─╮╭─╮   ╭─╮╭─╮   ╭─╮╭─╮ ╭─╮╭─╮▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Start │ ││ │ : │ ││ │ : │ ││ │ │ ││ │ Reset
 d Toggle dark mode  a Add  r Remove ▏^p palette

## What next?[¶](#what-next "Permanent link")

Congratulations on building your first Textual application! This tutorial has covered a lot of ground. If you are the type that prefers to learn a framework by coding, feel free. You could tweak `stopwatch.py` or look through the examples.

Read the guide for the full details on how to build sophisticated TUI applications with Textual.

May 11, 2025

[Previous

Help](../help/)
[Next

Guide](../guide/)

Copyright © Textualize, Inc

Made with
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
