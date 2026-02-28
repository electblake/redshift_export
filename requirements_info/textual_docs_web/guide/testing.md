[ ]
[ ]

[Skip to content](#testing)

[![logo](../../images/icons/logo light transparent.svg)](../.. "Textual")

Textual

Testing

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
  + [App Basics](../app/)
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
  + [ ]

    Testing

    [Testing](./)

    Table of contents
    - [What is testing?](#what-is-testing)
    - [Do you need to write tests?](#do-you-need-to-write-tests)
    - [Testing frameworks for Textual](#testing-frameworks-for-textual)
    - [Testing apps](#testing-apps)
    - [Simulating key presses](#simulating-key-presses)
    - [Simulating clicks](#simulating-clicks)

      * [Clicking the screen](#clicking-the-screen)
      * [Click offsets](#click-offsets)
      * [Double & triple clicks](#double-triple-clicks)
      * [Modifier keys](#modifier-keys)
    - [Changing the screen size](#changing-the-screen-size)
    - [Pausing the pilot](#pausing-the-pilot)
    - [Textual's tests](#textuals-tests)
    - [Snapshot testing](#snapshot-testing)

      * [Installing the plugin](#installing-the-plugin)
      * [Creating a snapshot test](#creating-a-snapshot-test)
      * [Catching a bug](#catching-a-bug)
      * [Pressing keys](#pressing-keys)
      * [Changing the terminal size](#changing-the-terminal-size)
      * [Running setup code](#running-setup-code)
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

* [What is testing?](#what-is-testing)
* [Do you need to write tests?](#do-you-need-to-write-tests)
* [Testing frameworks for Textual](#testing-frameworks-for-textual)
* [Testing apps](#testing-apps)
* [Simulating key presses](#simulating-key-presses)
* [Simulating clicks](#simulating-clicks)

  + [Clicking the screen](#clicking-the-screen)
  + [Click offsets](#click-offsets)
  + [Double & triple clicks](#double-triple-clicks)
  + [Modifier keys](#modifier-keys)
* [Changing the screen size](#changing-the-screen-size)
* [Pausing the pilot](#pausing-the-pilot)
* [Textual's tests](#textuals-tests)
* [Snapshot testing](#snapshot-testing)

  + [Installing the plugin](#installing-the-plugin)
  + [Creating a snapshot test](#creating-a-snapshot-test)
  + [Catching a bug](#catching-a-bug)
  + [Pressing keys](#pressing-keys)
  + [Changing the terminal size](#changing-the-terminal-size)
  + [Running setup code](#running-setup-code)

# Testing[¶](#testing "Permanent link")

Code testing is an important part of software development.
This chapter will cover how to write tests for your Textual apps.

## What is testing?[¶](#what-is-testing "Permanent link")

It is common to write tests alongside your app.
A *test* is simply a function that confirms your app is working correctly.

Learn more about testing

We recommend [Python Testing with pytest](https://pythontest.com/pytest-book/) for a comprehensive guide to writing tests.

## Do you need to write tests?[¶](#do-you-need-to-write-tests "Permanent link")

The short answer is "no", you don't *need* to write tests.

In practice however, it is almost always a good idea to write tests.
Writing code that is completely bug free is virtually impossible, even for experienced developers.
If you want to have confidence that your application will run as you intended it to, then you should write tests.
Your test code will help you find bugs early, and alert you if you accidentally break something in the future.

## Testing frameworks for Textual[¶](#testing-frameworks-for-textual "Permanent link")

Textual is an async framework powered by Python's [asyncio](https://docs.python.org/3/library/asyncio.html) library.
While Textual doesn't require a particular test framework, it must provide support for asyncio testing.

You can use any test framework you are familiar with, but we will be using [pytest](https://docs.pytest.org/)
along with the [pytest-asyncio](https://pytest-asyncio.readthedocs.io/) plugin in this chapter.

By default, the `pytest-asyncio` plugin requires each async test to be decorated with `@pytest.mark.asyncio`.
You can avoid having to add this marker to every async test
by setting `asyncio_mode = auto` in your pytest configuration
or by running pytest with the `--asyncio-mode=auto` option.

## Testing apps[¶](#testing-apps "Permanent link")

You can often test Textual code in the same way as any other app, and use similar techniques.
But when testing user interface interactions, you may need to use Textual's dedicated test features.

Let's write a simple Textual app so we can demonstrate how to test it.
The following app shows three buttons labelled "red", "green", and "blue".
Clicking one of those buttons or pressing a corresponding `R`, `G`, and `B` key will change the background color.

Although it is straightforward to test an app like this manually, it is not practical to click every button and hit every key in your app after changing a single line of code.
Tests allow us to automate such testing so we can quickly simulate user interactions and check the result.

To test our simple app we will use the [`run_test()`](../../api/app/#textual.app.App.run_test "            run_test

      async
  ") method on the `App` class.
This replaces the usual call to [`run()`](../../api/app/#textual.app.App.run "            run") and will run the app in *headless* mode, which prevents Textual from updating the terminal but otherwise behaves as normal.

The `run_test()` method is an *async context manager* which returns a [`Pilot`](../../api/pilot/#textual.pilot.Pilot "            Pilot") object.
You can use this object to interact with the app as if you were operating it with a keyboard and mouse.

Let's look at the tests for the example above:

test\_rgb.py

```
from rgb import RGBApp

from textual.color import Color

async def test_keys():  # (1)!
    """Test pressing keys has the desired result."""
    app = RGBApp()
    async with app.run_test() as pilot:  # (2)!
        # Test pressing the R key
        await pilot.press("r")  # (3)!
        assert app.screen.styles.background == Color.parse("red")  # (4)!

        # Test pressing the G key
        await pilot.press("g")
        assert app.screen.styles.background == Color.parse("green")

        # Test pressing the B key
        await pilot.press("b")
        assert app.screen.styles.background == Color.parse("blue")

        # Test pressing the X key
        await pilot.press("x")
        # No binding (so no change to the color)
        assert app.screen.styles.background == Color.parse("blue")

async def test_buttons():
    """Test pressing keys has the desired result."""
    app = RGBApp()
    async with app.run_test() as pilot:
        # Test clicking the "red" button
        await pilot.click("#red")  # (5)!
        assert app.screen.styles.background == Color.parse("red")

        # Test clicking the "green" button
        await pilot.click("#green")
        assert app.screen.styles.background == Color.parse("green")

        # Test clicking the "blue" button
        await pilot.click("#blue")
        assert app.screen.styles.background == Color.parse("blue")
```

1. The `run_test()` method requires that it run in a coroutine, so tests must use the `async` keyword.
2. This runs the app and returns a Pilot instance we can use to interact with it.
3. Simulates pressing the `R` key.
4. This checks that pressing the `R` key has resulted in the background color changing.
5. Simulates clicking on the widget with an `id` of `red` (the button labelled "Red").

There are two tests defined in `test_rgb.py`.
The first to test keys and the second to test button clicks.
Both tests first construct an instance of the app and then call `run_test()` to get a Pilot object.
The `test_keys` function simulates key presses with [`Pilot.press`](../../api/pilot/#textual.pilot.Pilot.press "            press

      async
  "), and `test_buttons` simulates button clicks with [`Pilot.click`](../../api/pilot/#textual.pilot.Pilot.click "            click

      async
  ").

After simulating a user interaction, Textual tests will typically check the state has been updated with an `assert` statement.
The `pytest` module will record any failures of these assert statements as a test fail.

If you run the tests with `pytest test_rgb.py` you should get 2 passes, which will confirm that the user will be able to click buttons or press the keys to change the background color.

If you later update this app, and accidentally break this functionality, one or more of your tests will fail.
Knowing which test has failed will help you quickly track down where your code was broken.

## Simulating key presses[¶](#simulating-key-presses "Permanent link")

We've seen how the [`press`](../../api/pilot/#textual.pilot.Pilot "            Pilot") method simulates keys.
You can also supply multiple keys to simulate the user typing into the app.
Here's an example of simulating the user typing the word "hello".

```
await pilot.press("h", "e", "l", "l", "o")
```

Each string creates a single keypress.
You can also use the name for non-printable keys (such as "enter") and the "ctrl+" modifier.
These are the same identifiers as used for key events, which you can experiment with by running `textual keys`.

## Simulating clicks[¶](#simulating-clicks "Permanent link")

You can simulate mouse clicks in a similar way with [`Pilot.click`](../../api/pilot/#textual.pilot.Pilot.click "            click

      async
  ").
If you supply a CSS selector Textual will simulate clicking on the matching widget.

Note

If there is another widget in front of the widget you want to click, you may end up clicking the topmost widget rather than the widget indicated in the selector.
This is generally what you want, because a real user would experience the same thing.

### Clicking the screen[¶](#clicking-the-screen "Permanent link")

If you don't supply a CSS selector, then the click will be relative to the screen.
For example, the following simulates a click at (0, 0):

```
await pilot.click()
```

### Click offsets[¶](#click-offsets "Permanent link")

If you supply an `offset` value, it will be added to the coordinates of the simulated click.
For example the following line would simulate a click at the coordinates (10, 5).

```
await pilot.click(offset=(10, 5))
```

If you combine this with a selector, then the offset will be relative to the widget.
Here's how you would click the line *above* a button.

```
await pilot.click(Button, offset=(0, -1))
```

### Double & triple clicks[¶](#double-triple-clicks "Permanent link")

You can simulate double and triple clicks by setting the `times` parameter.

```
await pilot.click(Button, times=2)  # Double click
await pilot.click(Button, times=3)  # Triple click
```

### Modifier keys[¶](#modifier-keys "Permanent link")

You can simulate clicks in combination with modifier keys, by setting the `shift`, `meta`, or `control` parameters.
Here's how you could simulate ctrl-clicking a widget with an ID of "slider":

```
await pilot.click("#slider", control=True)
```

## Changing the screen size[¶](#changing-the-screen-size "Permanent link")

The default size of a simulated app is (80, 24).
You may want to test what happens when the app has a different size.
To do this, set the `size` parameter of [`run_test`](../../api/app/#textual.app.App.run_test "            run_test

      async
  ") to a different size.
For example, here is how you would simulate a terminal resized to 100 columns and 50 lines:

```
async with app.run_test(size=(100, 50)) as pilot:
    ...
```

## Pausing the pilot[¶](#pausing-the-pilot "Permanent link")

Some actions in a Textual app won't change the state immediately.
For instance, messages may take a moment to bubble from the widget that sent them.
If you were to post a message and immediately `assert` you may find that it fails because the message hasn't yet been processed.

You can generally solve this by calling [`pause()`](../../api/pilot/#textual.pilot.Pilot.pause "            pause

      async
  ") which will wait for all pending messages to be processed.
You can also supply a `delay` parameter, which will insert a delay prior to waiting for pending messages.

## Textual's tests[¶](#textuals-tests "Permanent link")

Textual itself has a large battery of tests.
If you are interested in how we write tests, see the [tests/](https://github.com/Textualize/textual/tree/main/tests) directory in the Textual repository.

## Snapshot testing[¶](#snapshot-testing "Permanent link")

Snapshot testing is the process of recording the output of a test, and comparing it against the output from previous runs.

Textual uses snapshot testing internally to ensure that the builtin widgets look and function correctly in every release.
We've made the pytest plugin we built available for public use.

The [official Textual pytest plugin](https://github.com/Textualize/pytest-textual-snapshot) can help you catch otherwise difficult to detect visual changes in your app.

It works by generating an SVG *screenshot* (such as the images in these docs) from your app.
If the screenshot changes in any test run, you will have the opportunity to visually compare the new output against previous runs.

### Installing the plugin[¶](#installing-the-plugin "Permanent link")

You can install `pytest-textual-snapshot` using your favorite package manager (`pip`, `poetry`, etc.).

```
pip install pytest-textual-snapshot
```

### Creating a snapshot test[¶](#creating-a-snapshot-test "Permanent link")

With the package installed, you now have access to the `snap_compare` pytest fixture.

Let's look at an example of how we'd create a snapshot test for the [calculator app](https://github.com/Textualize/textual/blob/main/examples/calculator.py) below.

CalculatorApp

╶─╮ ╶╮ ╷ ╷╭─╴╭─╮╶─╮
 ─┤  │ ╰─┤╰─╮╰─┤┌─┘
╶─╯•╶┴╴  ╵╶─╯╶─╯╰─╴

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔

 C  +/-  %  ÷

▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔

 7  8  9  ×

▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔

 4  5  6  -

▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔

 1  2  3  +

▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔

 0  .  =

▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁

First, we need to create a new test and specify the path to the Python file containing the app.
This path should be relative to the location of the test.

```
def test_calculator(snap_compare):
    assert snap_compare("path/to/calculator.py")
```

Let's run the test as normal using `pytest`.

```
pytest
```

When this test runs for the first time, an SVG screenshot of the calculator app is generated, and the test will fail.
Snapshot tests always fail on the first run, since there's no previous version to compare the snapshot to.

![snapshot_report_console_output.png](../../images/testing/snapshot_report_console_output.png)

If you open the snapshot report in your browser, you'll see something like this:

![snapshot_report_example.png](../../images/testing/snapshot_report_example.png)

Tip

You can usually open the link directly from the terminal, but some terminal emulators may
require you to hold `Ctrl` or `Cmd` while clicking for links to work.

The report explains that there's "No history for this test".
It's our job to validate that the initial snapshot looks correct before proceeding.
Our calculator is rendering as we expect, so we'll save this snapshot:

```
pytest --snapshot-update
```

Warning

Only ever run pytest with `--snapshot-update` if you're happy with how the output looks
on the left hand side of the snapshot report. When using `--snapshot-update`, you're saying "I'm happy with all of the
screenshots in the snapshot test report, and they will now represent the ground truth which all future runs will be compared
against". As such, you should only run `pytest --snapshot-update` *after* running `pytest` and confirming the output looks good.

Now that our snapshot is saved, if we run `pytest` (with no arguments) again, the test will pass.
This is because the screenshot taken during this test run matches the one we saved earlier.

### Catching a bug[¶](#catching-a-bug "Permanent link")

The real power of snapshot testing comes from its ability to catch visual regressions which could otherwise easily be missed.

Imagine a new developer joins your team, and tries to make a few changes to the calculator.
While making this change they accidentally break some styling which removes the orange coloring from the buttons on the right of the app.
When they run `pytest`, they're presented with a report which reveals the damage:

![snapshot_report_diff_before.png](../../images/testing/snapshot_report_diff_before.png)

On the right, we can see our "historical" snapshot - this is the one we saved earlier.
On the left is how our app is currently rendering - clearly not how we intended!

We can click the "Show difference" toggle at the top right of the diff to overlay the two versions:

![snapshot_report_diff_after.png](../../images/testing/snapshot_report_diff_after.png)

This reveals another problem, which could easily be missed in a quick visual inspection -
our new developer has also deleted the number 4!

Tip

Snapshot tests work well in CI on all supported operating systems, and the snapshot
report is just an HTML file which can be exported as a build artifact.

### Pressing keys[¶](#pressing-keys "Permanent link")

You can simulate pressing keys before the snapshot is captured using the `press` parameter.

```
def test_calculator_pressing_numbers(snap_compare):
    assert snap_compare("path/to/calculator.py", press=["1", "2", "3"])
```

### Changing the terminal size[¶](#changing-the-terminal-size "Permanent link")

To capture the snapshot with a different terminal size, pass a tuple `(width, height)` as the `terminal_size` parameter.

```
def test_calculator(snap_compare):
    assert snap_compare("path/to/calculator.py", terminal_size=(50, 100))
```

### Running setup code[¶](#running-setup-code "Permanent link")

You can also run arbitrary code before the snapshot is captured using the `run_before` parameter.

In this example, we use `run_before` to hover the mouse cursor over the widget with ID `number-5`
before taking the snapshot.

```
def test_calculator_hover_number(snap_compare):
    async def run_before(pilot) -> None:
        await pilot.hover("#number-5")

    assert snap_compare("path/to/calculator.py", run_before=run_before)
```

For more information, visit the [`pytest-textual-snapshot` repo on GitHub](https://github.com/Textualize/pytest-textual-snapshot).

December 30, 2024

[Previous

Command Palette](../command_palette/)
[Next

Widgets](../../widget_gallery/)

Copyright © Textualize, Inc

Made with
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
