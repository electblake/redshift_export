[ ]
[ ]

[Skip to content](#app-basics)

[![logo](../../images/icons/logo light transparent.svg)](../.. "Textual")

Textual

App Basics

Initializing search

[GitHub](https://github.com/textualize/textual/ "Go to repository")

* [Home](../..)
* [Introduction](../../getting_started/)
* [Tutorial](../../tutorial/)
* [Guide](../)
* [Widgets](../../widget_gallery/)
* [Reference](../../reference/)
* [API](../../api/)
* [How To](../../how-to/)
* [FAQ](../../FAQ/)
* [Roadmap](../../roadmap/)
* [Blog](../../blog/)

[![logo](../../images/icons/logo light transparent.svg)](../.. "Textual")
Textual

[GitHub](https://github.com/textualize/textual/ "Go to repository")

* [Home](../..)
* [ ]

  Introduction

  Introduction
  + [Getting started](../../getting_started/)
  + [Help](../../help/)
* [Tutorial](../../tutorial/)
* [x]

  [Guide](../)

  Guide
  + [Devtools](../devtools/)
  + [ ]

    App Basics

    [App Basics](./)

    Table of contents
    - [The App class](#the-app-class)

      * [The run method](#the-run-method)

        + [Run inline](#run-inline)
        + [ANSI colors](#ansi-colors)
    - [Events](#events)

      * [Async events](#async-events)
    - [Widgets](#widgets)

      * [Composing](#composing)
      * [Mounting](#mounting)

        + [Awaiting mount](#awaiting-mount)
    - [Exiting](#exiting)

      * [Return type](#return-type)
      * [Return code](#return-code)
    - [Suspending](#suspending)

      * [Suspend context manager](#suspend-context-manager)
      * [Suspending from foreground](#suspending-from-foreground)
    - [CSS](#css)

      * [Classvar CSS](#classvar-css)
    - [Title and subtitle](#title-and-subtitle)
    - [What's next](#whats-next)
  + [Styles](../styles/)
  + [Textual CSS](../CSS/)
  + [DOM Queries](../queries/)
  + [Layout](../layout/)
  + [Events and Messages](../events/)
  + [Input](../input/)
  + [Actions](../actions/)
  + [Reactivity](../reactivity/)
  + [Themes](../design/)
  + [Widgets](../widgets/)
  + [Content](../content/)
  + [Animation](../animation/)
  + [Screens](../screens/)
  + [Workers](../workers/)
  + [Command Palette](../command_palette/)
  + [Testing](../testing/)
* [Widgets](../../widget_gallery/)
* [ ]

  [Reference](../../reference/)

  Reference
  + [ ]

    [CSS Types](../../css_types/)

    CSS Types
    - [<border>](../../css_types/border/)
    - [<color>](../../css_types/color/)
    - [<hatch>](../../css_types/hatch/)
    - [<horizontal>](../../css_types/horizontal/)
    - [<integer>](../../css_types/integer/)
    - [<keyline>](../../css_types/keyline/)
    - [<name>](../../css_types/name/)
    - [<number>](../../css_types/number/)
    - [<overflow>](../../css_types/overflow/)
    - [<pointer>](../../css_types/pointer/)
    - [<position>](../../css_types/position/)
    - [<percentage>](../../css_types/percentage/)
    - [<scalar>](../../css_types/scalar/)
    - [<text-align>](../../css_types/text_align/)
    - [<text-style>](../../css_types/text_style/)
    - [<vertical>](../../css_types/vertical/)
  + [ ]

    [Events](../../events/)

    Events
    - [AppBlur](../../events/app_blur/)
    - [AppFocus](../../events/app_focus/)
    - [Blur](../../events/blur/)
    - [Click](../../events/click/)
    - [DescendantBlur](../../events/descendant_blur/)
    - [DescendantFocus](../../events/descendant_focus/)
    - [Enter](../../events/enter/)
    - [Focus](../../events/focus/)
    - [Hide](../../events/hide/)
    - [Key](../../events/key/)
    - [Leave](../../events/leave/)
    - [Load](../../events/load/)
    - [Mount](../../events/mount/)
    - [MouseCapture](../../events/mouse_capture/)
    - [MouseDown](../../events/mouse_down/)
    - [MouseMove](../../events/mouse_move/)
    - [MouseRelease](../../events/mouse_release/)
    - [MouseScrollDown](../../events/mouse_scroll_down/)
    - [MouseScrollUp](../../events/mouse_scroll_up/)
    - [MouseUp](../../events/mouse_up/)
    - [Paste](../../events/paste/)
    - [Print](../../events/print/)
    - [Resize](../../events/resize/)
    - [ScreenResume](../../events/screen_resume/)
    - [ScreenSuspend](../../events/screen_suspend/)
    - [Show](../../events/show/)
    - [Unmount](../../events/unmount/)
  + [ ]

    [Styles](../../styles/)

    Styles
    - [Align](../../styles/align/)
    - [Background](../../styles/background/)
    - [Background-tint](../../styles/background_tint/)
    - [Border](../../styles/border/)
    - [Border-subtitle-align](../../styles/border_subtitle_align/)
    - [Border-subtitle-background](../../styles/border_subtitle_background/)
    - [Border-subtitle-color](../../styles/border_subtitle_color/)
    - [Border-subtitle-style](../../styles/border_subtitle_style/)
    - [Border-title-align](../../styles/border_title_align/)
    - [Border-title-background](../../styles/border_title_background/)
    - [Border-title-color](../../styles/border_title_color/)
    - [Border-title-style](../../styles/border_title_style/)
    - [Box-sizing](../../styles/box_sizing/)
    - [Color](../../styles/color/)
    - [Content-align](../../styles/content_align/)
    - [Display](../../styles/display/)
    - [Dock](../../styles/dock/)
    - [ ]

      [Grid](../../styles/grid/)

      Grid
      * [Column-span](../../styles/grid/column_span/)
      * [Grid-columns](../../styles/grid/grid_columns/)
      * [Grid-gutter](../../styles/grid/grid_gutter/)
      * [Grid-rows](../../styles/grid/grid_rows/)
      * [Grid-size](../../styles/grid/grid_size/)
      * [Row-span](../../styles/grid/row_span/)
    - [Hatch](../../styles/hatch/)
    - [Height](../../styles/height/)
    - [Keyline](../../styles/keyline/)
    - [Layer](../../styles/layer/)
    - [Layers](../../styles/layers/)
    - [Layout](../../styles/layout/)
    - [ ]

      [Links](../../styles/links/)

      Links
      * [Link-background](../../styles/links/link_background/)
      * [Link-background-hover](../../styles/links/link_background_hover/)
      * [Link-color](../../styles/links/link_color/)
      * [Link-color-hover](../../styles/links/link_color_hover/)
      * [Link-style](../../styles/links/link_style/)
      * [Link-style-hover](../../styles/links/link_style_hover/)
    - [Margin](../../styles/margin/)
    - [Max-height](../../styles/max_height/)
    - [Max-width](../../styles/max_width/)
    - [Min-height](../../styles/min_height/)
    - [Min-width](../../styles/min_width/)
    - [Offset](../../styles/offset/)
    - [Opacity](../../styles/opacity/)
    - [Outline](../../styles/outline/)
    - [Overflow](../../styles/overflow/)
    - [Padding](../../styles/padding/)
    - [Pointer](../../styles/pointer/)
    - [Position](../../styles/position/)
    - [ ]

      [Scrollbar colors](../../styles/scrollbar_colors/)

      Scrollbar colors
      * [Scrollbar-background](../../styles/scrollbar_colors/scrollbar_background/)
      * [Scrollbar-background-active](../../styles/scrollbar_colors/scrollbar_background_active/)
      * [Scrollbar-background-hover](../../styles/scrollbar_colors/scrollbar_background_hover/)
      * [Scrollbar-color](../../styles/scrollbar_colors/scrollbar_color/)
      * [Scrollbar-color-active](../../styles/scrollbar_colors/scrollbar_color_active/)
      * [Scrollbar-color-hover](../../styles/scrollbar_colors/scrollbar_color_hover/)
      * [Scrollbar-corner-color](../../styles/scrollbar_colors/scrollbar_corner_color/)
    - [Scrollbar-gutter](../../styles/scrollbar_gutter/)
    - [Scrollbar-size](../../styles/scrollbar_size/)
    - [Scrollbar-visibility](../../styles/scrollbar_visibility/)
    - [Text-align](../../styles/text_align/)
    - [Text-opacity](../../styles/text_opacity/)
    - [Text-overflow](../../styles/text_overflow/)
    - [Text-wrap](../../styles/text_wrap/)
    - [Text-style](../../styles/text_style/)
    - [Tint](../../styles/tint/)
    - [Visibility](../../styles/visibility/)
    - [Width](../../styles/width/)
  + [ ]

    [Widgets](../../widgets/)

    Widgets
    - [Button](../../widgets/button/)
    - [Checkbox](../../widgets/checkbox/)
    - [Collapsible](../../widgets/collapsible/)
    - [ContentSwitcher](../../widgets/content_switcher/)
    - [DataTable](../../widgets/data_table/)
    - [Digits](../../widgets/digits/)
    - [DirectoryTree](../../widgets/directory_tree/)
    - [Footer](../../widgets/footer/)
    - [Header](../../widgets/header/)
    - [Input](../../widgets/input/)
    - [Label](../../widgets/label/)
    - [Link](../../widgets/link/)
    - [ListItem](../../widgets/list_item/)
    - [ListView](../../widgets/list_view/)
    - [LoadingIndicator](../../widgets/loading_indicator/)
    - [Log](../../widgets/log/)
    - [MarkdownViewer](../../widgets/markdown_viewer/)
    - [Markdown](../../widgets/markdown/)
    - [MaskedInput](../../widgets/masked_input/)
    - [OptionList](../../widgets/option_list/)
    - [Placeholder](../../widgets/placeholder/)
    - [Pretty](../../widgets/pretty/)
    - [ProgressBar](../../widgets/progress_bar/)
    - [RadioButton](../../widgets/radiobutton/)
    - [RadioSet](../../widgets/radioset/)
    - [RichLog](../../widgets/rich_log/)
    - [Rule](../../widgets/rule/)
    - [Select](../../widgets/select/)
    - [SelectionList](../../widgets/selection_list/)
    - [Sparkline](../../widgets/sparkline/)
    - [Static](../../widgets/static/)
    - [Switch](../../widgets/switch/)
    - [TabbedContent](../../widgets/tabbed_content/)
    - [Tabs](../../widgets/tabs/)
    - [TextArea](../../widgets/text_area/)
    - [Toast](../../widgets/toast/)
    - [Tree](../../widgets/tree/)
* [ ]

  [API](../../api/)

  API
  + [textual.app](../../api/app/)
  + [textual.await\_complete](../../api/await_complete/)
  + [textual.await\_remove](../../api/await_remove/)
  + [textual.binding](../../api/binding/)
  + [textual.cache](../../api/cache/)
  + [textual.color](../../api/color/)
  + [textual.command](../../api/command/)
  + [textual.constants](../../api/constants/)
  + [textual.containers](../../api/containers/)
  + [textual.compose](../../api/compose/)
  + [textual.content](../../api/content/)
  + [textual.coordinate](../../api/coordinate/)
  + [textual.dom](../../api/dom_node/)
  + [textual.events](../../api/events/)
  + [textual.errors](../../api/errors/)
  + [textual.filter](../../api/filter/)
  + [textual.fuzzy](../../api/fuzzy_matcher/)
  + [textual.geometry](../../api/geometry/)
  + [textual.getters](../../api/getters/)
  + [textual.highlight](../../api/highlight/)
  + [textual.layout](../../api/layout/)
  + [textual.lazy](../../api/lazy/)
  + [textual](../../api/logger/)
  + [textual.logging](../../api/logging/)
  + [textual.map\_geometry](../../api/map_geometry/)
  + [textual.markup](../../api/markup/)
  + [textual.message\_pump](../../api/message_pump/)
  + [textual.message](../../api/message/)
  + [textual.on](../../api/on/)
  + [textual.pilot](../../api/pilot/)
  + [textual.css.query](../../api/query/)
  + [textual.reactive](../../api/reactive/)
  + [textual.renderables](../../api/renderables/)
  + [textual.screen](../../api/screen/)
  + [textual.scrollbar](../../api/scrollbar/)
  + [textual.scroll\_view](../../api/scroll_view/)
  + [textual.signal](../../api/signal/)
  + [textual.strip](../../api/strip/)
  + [textual.suggester](../../api/suggester/)
  + [textual.system\_commands](../../api/system_commands_source/)
  + [textual.timer](../../api/timer/)
  + [textual.types](../../api/types/)
  + [textual.validation](../../api/validation/)
  + [textual.walk](../../api/walk/)
  + [textual.widget](../../api/widget/)
  + [textual.work](../../api/work/)
  + [textual.worker](../../api/worker/)
  + [textual.worker\_manager](../../api/worker_manager/)
* [ ]

  [How To](../../how-to/)

  How To
  + [Center things](../../how-to/center-things/)
  + [Design a Layout](../../how-to/design-a-layout/)
  + [Package a Textual app with Hatch](../../how-to/package-with-hatch/)
  + [Render and compose](../../how-to/render-and-compose/)
  + [Style Inline Apps](../../how-to/style-inline-apps/)
  + [Save time with Textual containers](../../how-to/work-with-containers/)
* [FAQ](../../FAQ/)
* [Roadmap](../../roadmap/)
* [ ]

  [Blog](../../blog/)

  Blog
  + [ ]

    Archive

    Archive
    - [2025](../../blog/archive/2025/)
    - [2024](../../blog/archive/2024/)
    - [2023](../../blog/archive/2023/)
    - [2022](../../blog/archive/2022/)
  + [ ]

    Categories

    Categories
    - [DevLog](../../blog/category/devlog/)
    - [News](../../blog/category/news/)
    - [Release](../../blog/category/release/)

Table of contents

* [The App class](#the-app-class)

  + [The run method](#the-run-method)

    - [Run inline](#run-inline)
    - [ANSI colors](#ansi-colors)
* [Events](#events)

  + [Async events](#async-events)
* [Widgets](#widgets)

  + [Composing](#composing)
  + [Mounting](#mounting)

    - [Awaiting mount](#awaiting-mount)
* [Exiting](#exiting)

  + [Return type](#return-type)
  + [Return code](#return-code)
* [Suspending](#suspending)

  + [Suspend context manager](#suspend-context-manager)
  + [Suspending from foreground](#suspending-from-foreground)
* [CSS](#css)

  + [Classvar CSS](#classvar-css)
* [Title and subtitle](#title-and-subtitle)
* [What's next](#whats-next)

# App Basics[¶](#app-basics "Permanent link")

In this chapter we will cover how to use Textual's App class to create an application. Just enough to get you up to speed. We will go into more detail in the following chapters.

## The App class[¶](#the-app-class "Permanent link")

The first step in building a Textual app is to import the [App](../../api/app/#textual.app.App "            App") class and create a subclass. Let's look at the simplest app class:

```
from textual.app import App

class MyApp(App):
    pass
```

### The run method[¶](#the-run-method "Permanent link")

To run an app we create an instance and call [run()](../../api/app/#textual.app.App.run "            run").

simple02.py

```
from textual.app import App

class MyApp(App):
    pass

if __name__ == "__main__":
    app = MyApp()
    app.run()
```

Apps don't get much simpler than this—don't expect it to do much.

Tip

The `__name__ == "__main__":` condition is true only if you run the file with `python` command. This allows us to import `app` without running the app immediately. It also allows the [devtools run](../devtools/#run) command to run the app in development mode. See the [Python docs](https://docs.python.org/3/library/__main__.html#idiomatic-usage) for more information.

If we run this app with `python simple02.py` you will see a blank terminal, something like the following:

MyApp

When you call [App.run()](../../api/app/#textual.app.App.run "            run") Textual puts the terminal into a special state called *application mode*. When in application mode the terminal will no longer echo what you type. Textual will take over responding to user input (keyboard and mouse) and will update the visible portion of the terminal (i.e. the *screen*).

If you hit `Ctrl`+`Q` Textual will exit application mode and return you to the command prompt. Any content you had in the terminal prior to application mode will be restored.

#### Run inline[¶](#run-inline "Permanent link")

Added in version 0.55.0

You can also run apps in *inline* mode, which will cause the app to appear beneath the prompt (and won't go into application mode).
Inline apps are useful for tools that integrate closely with the typical workflow of a terminal.

To run an app in inline mode set the `inline` parameter to `True` when you call [App.run()](../../api/app/#textual.app.App.run "            run"). See [Style Inline Apps](../../how-to/style-inline-apps/) for how to apply additional styles to inline apps.

Note

Inline mode is not currently supported on Windows.

#### ANSI colors[¶](#ansi-colors "Permanent link")

Added in version 0.80.0

Terminals support 16 theme-able *ANSI* colors, which you can personalize from your terminal settings.
By default, Textual will replace these colors with its own color choices (see the [FAQ for details](../../FAQ/#why-doesnt-textual-support-ansi-themes)).

You can disable this behavior by setting `ansi_color=True` in the [App constructor](../../api/app/#textual.app.App "            App").

We recommend the default behavior for full-screen apps, but you may want to preserve ANSI colors in [inline](#run-inline) apps.

## Events[¶](#events "Permanent link")

Textual has an [event system](../events/) you can use to respond to key presses, mouse actions, and internal state changes. Event handlers are methods prefixed with `on_` followed by the name of the event.

One such event is the *mount* event which is sent to an application after it enters application mode. You can respond to this event by defining a method called `on_mount`.

Another such event is the *key* event which is sent when the user presses a key. The following example contains handlers for both those events:

event01.py

```
from textual.app import App
from textual import events

class EventApp(App):

    COLORS = [
        "white",
        "maroon",
        "red",
        "purple",
        "fuchsia",
        "olive",
        "yellow",
        "navy",
        "teal",
        "aqua",
    ]

    def on_mount(self) -> None:
        self.screen.styles.background = "darkblue"

    def on_key(self, event: events.Key) -> None:
        if event.key.isdecimal():
            self.screen.styles.background = self.COLORS[int(event.key)]

if __name__ == "__main__":
    app = EventApp()
    app.run()
```

The `on_mount` handler sets the `self.screen.styles.background` attribute to `"darkblue"` which (as you can probably guess) turns the background blue. Since the mount event is sent immediately after entering application mode, you will see a blue screen when you run this code.

EventApp

When you press a key, the key event handler (`on_key`) which will receive a [Key](../../api/events/#textual.events.Key "            Key") instance.
If you don't require the event in your handler, you can omit it.

Events may contain additional information which you can inspect in the handler.
In the case of the [Key](../../api/events/#textual.events.Key "            Key") event, there is a `key` attribute which is the name of the key that was pressed.
The `on_key` method above uses this attribute to change the background color if any of the keys from `0` to `9` are pressed.

### Async events[¶](#async-events "Permanent link")

Textual is powered by Python's [asyncio](https://docs.python.org/3/library/asyncio.html) framework which uses the `async` and `await` keywords.

Textual knows to *await* your event handlers if they are coroutines (i.e. prefixed with the `async` keyword). Regular functions are generally fine unless you plan on integrating other async libraries (such as [httpx](https://www.python-httpx.org/) for reading data from the internet).

Tip

For a friendly introduction to async programming in Python, see FastAPI's [concurrent burgers](https://fastapi.tiangolo.com/async/) article.

## Widgets[¶](#widgets "Permanent link")

Widgets are self-contained components responsible for generating the output for a portion of the screen. Widgets respond to events in much the same way as the App. Most apps that do anything interesting will contain at least one (and probably many) widgets which together form a User Interface.

Widgets can be as simple as a piece of text, a button, or a fully-fledged component like a text editor or file browser (which may contain widgets of their own).

### Composing[¶](#composing "Permanent link")

To add widgets to your app implement a [`compose()`](../../api/app/#textual.app.App.compose "            compose") method which should return an iterable of `Widget` instances. A list would work, but it is convenient to yield widgets, making the method a *generator*.

The following example imports a builtin `Welcome` widget and yields it from `App.compose()`.

widgets01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Welcome

class WelcomeApp(App):
    def compose(self) -> ComposeResult:
        yield Welcome()

    def on_button_pressed(self) -> None:
        self.exit()

if __name__ == "__main__":
    app = WelcomeApp()
    app.run()
```

When you run this code, Textual will *mount* the `Welcome` widget which contains Markdown content and a button:

WelcomeApp

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃Welcome!┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Textual is a TUI, or Text User Interface, framework for Python inspired by
modern web development. We hope you enjoy using Textual!

Dune quote

▌ "I must not fear.Fear is the mind-killer.Fear is the little-death that
▌ brings total obliteration.I will face my fear.I will permit it to pass
▌ over me and through me.And when it has gone past, I will turn the inner
▌ eye to see its path.Where the fear has gone there will be nothing. Only
▌ I will remain."

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 OK
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

Notice the `on_button_pressed` method which handles the [Button.Pressed](../../widgets/button/#textual.widgets.Button " Button") event sent by a button contained in the `Welcome` widget. The handler calls [App.exit()](../../api/app/#textual.app.App.exit "            exit") to exit the app.

### Mounting[¶](#mounting "Permanent link")

While composing is the preferred way of adding widgets when your app starts it is sometimes necessary to add new widget(s) in response to events. You can do this by calling [mount()](../../api/widget/#textual.widget.Widget.mount "            mount") which will add a new widget to the UI.

Here's an app which adds a welcome widget in response to any key press:

widgets02.py

```
from textual.app import App
from textual.widgets import Welcome

class WelcomeApp(App):
    def on_key(self) -> None:
        self.mount(Welcome())

    def on_button_pressed(self) -> None:
        self.exit()

if __name__ == "__main__":
    app = WelcomeApp()
    app.run()
```

When you first run this you will get a blank screen. Press any key to add the welcome widget. You can even press a key multiple times to add several widgets.

WelcomeApp

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃Welcome!┃▂▂
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Textual is a TUI, or Text User Interface, framework for Python inspired by
modern web development. We hope you enjoy using Textual!

Dune quote

▌ "I must not fear.Fear is the mind-killer.Fear is the little-death
▌ that brings total obliteration.I will face my fear.I will permit it
▌ to pass over me and through me.And when it has gone past, I will turn
▌ the inner eye to see its path.Where the fear has gone there will be
▌ nothing. Only I will remain."

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 OK
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

#### Awaiting mount[¶](#awaiting-mount "Permanent link")

When you mount a widget, Textual will mount everything the widget *composes*.
Textual guarantees that the mounting will be complete by the *next* message handler, but not immediately after the call to `mount()`.
This may be a problem if you want to make any changes to the widget in the same message handler.

Let's first illustrate the problem with an example.
The following code will mount the Welcome widget in response to a key press.
It will also attempt to modify the Button in the Welcome widget by changing its label from "OK" to "YES!".

```
from textual.app import App
from textual.widgets import Button, Welcome

class WelcomeApp(App):
    def on_key(self) -> None:
        self.mount(Welcome())
        self.query_one(Button).label = "YES!" # (1)!

if __name__ == "__main__":
    app = WelcomeApp()
    app.run()
```

1. See [queries](../queries/) for more information on the `query_one` method.

If you run this example, you will find that Textual raises a [NoMatches](../../api/query/#textual.css.query.NoMatches "            NoMatches") exception when you press a key.
This is because the mount process has not yet completed when we attempt to change the button.

To solve this we can optionally await the result of `mount()`, which requires we make the function `async`.
This guarantees that by the following line, the Button has been mounted, and we can change its label.

```
from textual.app import App
from textual.widgets import Button, Welcome

class WelcomeApp(App):
    async def on_key(self) -> None:
        await self.mount(Welcome())
        self.query_one(Button).label = "YES!"

if __name__ == "__main__":
    app = WelcomeApp()
    app.run()
```

Here's the output. Note the changed button text:

WelcomeApp

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃Welcome!┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Textual is a TUI, or Text User Interface, framework for Python inspired by
modern web development. We hope you enjoy using Textual!

Dune quote

▌ "I must not fear.Fear is the mind-killer.Fear is the little-death that
▌ brings total obliteration.I will face my fear.I will permit it to pass
▌ over me and through me.And when it has gone past, I will turn the inner
▌ eye to see its path.Where the fear has gone there will be nothing. Only
▌ I will remain."

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 YES!
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

## Exiting[¶](#exiting "Permanent link")

An app will run until you call [App.exit()](../../api/app/#textual.app.App.exit "            exit") which will exit application mode and the [run](../../api/app/#textual.app.App.run "            run") method will return. If this is the last line in your code you will return to the command prompt.

The exit method will also accept an optional positional value to be returned by `run()`. The following example uses this to return the `id` (identifier) of a clicked button.

question01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Label, Button

class QuestionApp(App[str]):
    def compose(self) -> ComposeResult:
        yield Label("Do you love Textual?")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = QuestionApp()
    reply = app.run()
    print(reply)
```

Running this app will give you the following:

QuestionApp

Do you love Textual?
▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Yes
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁
▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 No
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

Clicking either of those buttons will exit the app, and the `run()` method will return either `"yes"` or `"no"` depending on button clicked.

### Return type[¶](#return-type "Permanent link")

You may have noticed that we subclassed `App[str]` rather than the usual `App`.

question01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Label, Button

class QuestionApp(App[str]):
    def compose(self) -> ComposeResult:
        yield Label("Do you love Textual?")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = QuestionApp()
    reply = app.run()
    print(reply)
```

The addition of `[str]` tells mypy that `run()` is expected to return a string. It may also return `None` if [App.exit()](../../api/app/#textual.app.App.exit "            exit") is called without a return value, so the return type of `run` will be `str | None`. Replace the `str` in `[str]` with the type of the value you intend to call the exit method with.

Typing in Textual

Type annotations are entirely optional (but recommended) with Textual.

### Return code[¶](#return-code "Permanent link")

When you exit a Textual app with [`App.exit()`](../../api/app/#textual.app.App.exit "            exit"), you can optionally specify a *return code* with the `return_code` parameter.

What are return codes?

Returns codes are a standard feature provided by your operating system.
When any application exits it can return an integer to indicate if it was successful or not.
A return code of `0` indicates success, any other value indicates that an error occurred.
The exact meaning of a non-zero return code is application-dependant.

When a Textual app exits normally, the return code will be `0`. If there is an unhandled exception, Textual will set a return code of `1`.
You may want to set a different value for the return code if there is error condition that you want to differentiate from an unhandled exception.

Here's an example of setting a return code for an error condition:

```
if critical_error:
    self.exit(return_code=4, message="Critical error occurred")
```

The app's return code can be queried with `app.return_code`, which will be `None` if it hasn't been set, or an integer.

Textual won't explicitly exit the process.
To exit the app with a return code, you should call `sys.exit`.
Here's how you might do that:

```
if __name__ == "__main__"
    app = MyApp()
    app.run()
    import sys
    sys.exit(app.return_code or 0)
```

## Suspending[¶](#suspending "Permanent link")

A Textual app may be suspended so you can leave application mode for a period of time.
This is often used to temporarily replace your app with another terminal application.

You could use this to allow the user to edit content with their preferred text editor, for example.

Info

App suspension is unavailable with [textual-web](https://github.com/Textualize/textual-web).

### Suspend context manager[¶](#suspend-context-manager "Permanent link")

You can use the [App.suspend](/api/app/#textual.app.App.suspend) context manager to suspend your app.
The following Textual app will launch [vim](https://www.vim.org/) (a text editor) when the user clicks a button:

### Suspending from foreground[¶](#suspending-from-foreground "Permanent link")

On Unix and Unix-like systems (GNU/Linux, macOS, etc) Textual has support for the user pressing a key combination to suspend the application as the foreground process.
Ordinarily this key combination is `Ctrl`+`Z`;
in a Textual application this is disabled by default, but an action is provided ([`action_suspend_process`](/api/app/#textual.app.App.action_suspend_process)) that you can bind in the usual way.
For example:

Note

If `suspend_process` is called on Windows, or when your application is being hosted under Textual Web, the call will be ignored.

## CSS[¶](#css "Permanent link")

Textual apps can reference [CSS](../CSS/) files which define how your app and widgets will look, while keeping your project free of messy display related code.

Info

Textual apps typically use the extension `.tcss` for external CSS files to differentiate them from browser (`.css`) files.

The chapter on [Textual CSS](../CSS/) describes how to use CSS in detail. For now let's look at how your app references external CSS files.

The following example enables loading of CSS by adding a `CSS_PATH` class variable:

question02.py

```
from textual.app import App, ComposeResult
from textual.widgets import Button, Label

class QuestionApp(App[str]):
    CSS_PATH = "question02.tcss"

    def compose(self) -> ComposeResult:
        yield Label("Do you love Textual?", id="question")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = QuestionApp()
    reply = app.run()
    print(reply)
```

Note

We also added an `id` to the `Label`, because we want to style it in the CSS.

If the path is relative (as it is above) then it is taken as relative to where the app is defined. Hence this example references `"question01.tcss"` in the same directory as the Python code. Here is that CSS file:

question02.tcss

```
Screen {
    layout: grid;
    grid-size: 2;
    grid-gutter: 2;
    padding: 2;
}
#question {
    width: 100%;
    height: 100%;
    column-span: 2;
    content-align: center bottom;
    text-style: bold;
}

Button {
    width: 100%;
}
```

When `"question02.py"` runs it will load `"question02.tcss"` and update the app and widgets accordingly. Even though the code is almost identical to the previous sample, the app now looks quite different:

QuestionApp

Do you love Textual?

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Yes  No
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

### Classvar CSS[¶](#classvar-css "Permanent link")

While external CSS files are recommended for most applications, and enable some cool features like *live editing*, you can also specify the CSS directly within the Python code.

To do this set a `CSS` class variable on the app to a string containing your CSS.

Here's the question app with classvar CSS:

question03.py

```
from textual.app import App, ComposeResult
from textual.widgets import Label, Button

class QuestionApp(App[str]):
    CSS = """
    Screen {
        layout: grid;
        grid-size: 2;
        grid-gutter: 2;
        padding: 2;
    }
    #question {
        width: 100%;
        height: 100%;
        column-span: 2;
        content-align: center bottom;
        text-style: bold;
    }

    Button {
        width: 100%;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("Do you love Textual?", id="question")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = QuestionApp()
    reply = app.run()
    print(reply)
```

## Title and subtitle[¶](#title-and-subtitle "Permanent link")

Textual apps have a `title` attribute which is typically the name of your application, and an optional `sub_title` attribute which adds additional context (such as the file your are working on).
By default, `title` will be set to the name of your App class, and `sub_title` is empty.
You can change these defaults by defining `TITLE` and `SUB_TITLE` class variables. Here's an example of that:

question\_title01.py

```
from textual.app import App, ComposeResult
from textual.widgets import Button, Header, Label

class MyApp(App[str]):
    CSS_PATH = "question02.tcss"
    TITLE = "A Question App"
    SUB_TITLE = "The most important question"

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Do you love Textual?", id="question")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = MyApp()
    reply = app.run()
    print(reply)
```

Note that the title and subtitle are displayed by the builtin [Header](../../widgets/header/) widget at the top of the screen:

A Question App

⭘A Question App — The most important question

Do you love Textual?

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Yes  No
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

You can also set the title attributes dynamically within a method of your app. The following example sets the title and subtitle in response to a key press:

question\_title02.py

```
from textual.app import App, ComposeResult
from textual.events import Key
from textual.widgets import Button, Header, Label

class MyApp(App[str]):
    CSS_PATH = "question02.tcss"
    TITLE = "A Question App"
    SUB_TITLE = "The most important question"

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Do you love Textual?", id="question")
        yield Button("Yes", id="yes", variant="primary")
        yield Button("No", id="no", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.exit(event.button.id)

    def on_key(self, event: Key):
        self.title = event.key
        self.sub_title = f"You just pressed {event.key}!"

if __name__ == "__main__":
    app = MyApp()
    reply = app.run()
    print(reply)
```

If you run this app and press the `T` key, you should see the header update accordingly:

A Question App

⭘t — You just pressed t!

Do you love Textual?

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
 Yes  No
▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

Info

Note that there is no need to explicitly refresh the screen when setting the title attributes. This is an example of [reactivity](../reactivity/), which we will cover later in the guide.

## What's next[¶](#whats-next "Permanent link")

In the following chapter we will learn more about how to apply styles to your widgets and app.

February 7, 2025

[Previous

Devtools](../devtools/)
[Next

Styles](../styles/)

Copyright © Textualize, Inc

Made with
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
