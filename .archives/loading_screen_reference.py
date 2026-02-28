#!/usr/bin/env python3

from time import sleep

from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Label, ProgressBar, Static


LOADING_ASCII_ART = """
                                                                     
                                                                     
                                                                     
            ####                                 **+++               
           ########**                          ***+++++++            
          #######********                     **+++++++++++++        
         #######*************               ***+++++++++++++++++     
        ######*********************      *****++++++++++++++++++++   
       ######********************************+++++++++++++++++++++   
      ######********************************+++++++++++++++++++++    
      #####********************************+++++++++++++++++++++     
     #####********************************++++++++++++++++++++       
      ###********************************++++++++++++++++++++        
           *****************************+++++++++++++++++++          
              ************************+++++++++++++++++++            
                   ******************++++++++++++++++++              
                        ************++++++++++++++++                 
                             *****++++++++++++++                     
                    ++++++++++++++******                             
                +++++++++++++++++*************                       
              ++++++++++++++++++******************                   
           *+++++++++++++++++++***********************               
         +++++++++++++++++++++****************************           
        +++++++++++++++++++++*******************************###      
      *++++++++++++++++++++********************************#####     
     +++++++++++++++++++++*******************************######      
    +++++++++++++++++++++********************************######      
   ++++++++++++++++++++********************************#######       
   ++++++++++++++++++++*****       *******************#######        
     ++++++++++++++++****               *************#######         
        ++++++++++++***                     ********#######          
           ++++++++***                          ***#######           
               +++**                                #####            
                                                                     
                                                                     
                                                                     
""".strip("\n")


class LoadingScreenReferenceApp(App[None]):
    CSS = """
    Screen {
        layout: vertical;
    }
    #main_content {
        width: 100%;
        height: 1fr;
        align: center middle;
        content-align: center middle;
    }
    #ready_panel {
        width: 80;
        border: round $accent;
        padding: 1 2;
        content-align: center middle;
    }
    #loading {
        width: 100%;
        height: 1fr;
        align: center middle;
        content-align: center middle;
    }
    #loading_panel {
        width: 90;
        height: auto;
        border: round #4da3ff;
        background: $surface;
        padding: 1 2;
        align: center middle;
        content-align: center middle;
    }
    #loading_text {
        width: 100%;
        content-align: center middle;
        margin-bottom: 1;
    }
    #loading_bar {
        width: 85%;
    }
    #loading_art {
        width: 100%;
        margin-top: 1;
        content-align: center middle;
        color: #4da3ff;
    }
    """

    BINDINGS = [("r", "restart_loading", "Restart")]

    def compose(self) -> ComposeResult:
        with Container(id="main_content"):
            with Container(id="ready_panel"):
                yield Static("Main content is ready.", id="ready_text")
        with Container(id="loading"):
            with Container(id="loading_panel"):
                yield Label("Loading...", id="loading_text")
                yield ProgressBar(
                    total=None,
                    show_percentage=False,
                    show_eta=False,
                    id="loading_bar",
                )
                yield Static(LOADING_ASCII_ART, id="loading_art")

    def on_mount(self) -> None:
        loading_panel = self.query_one("#loading_panel", Container)
        loading_panel.border_title = "Loading"
        loading_panel.styles.border_title_color = "#4da3ff"
        loading_panel.styles.border_title_align = "center"
        self._start_loading()

    def action_restart_loading(self) -> None:
        self._start_loading()

    def _set_loading(
        self, message: str, total: int | None = None, progress: int = 0
    ) -> None:
        self.query_one("#main_content", Container).display = False
        self.query_one("#loading", Container).display = True
        self.query_one("#loading_text", Label).update(message)
        self.query_one("#loading_bar", ProgressBar).update(total=total, progress=progress)

    def _set_ready(self) -> None:
        self.query_one("#main_content", Container).display = True
        self.query_one("#loading", Container).display = False

    def _update_loading_progress(
        self, page: int, batch_count: int, visible_count: int
    ) -> None:
        self.query_one("#loading_text", Label).update(
            f"Loading spaces... page {page} ({batch_count} fetched, {visible_count} visible)"
        )
        self.query_one("#loading_bar", ProgressBar).advance(1)

    def _start_loading(self) -> None:
        self._set_loading("Loading spaces...", total=None, progress=0)
        self.run_worker(self._demo_loading_worker, thread=True, exclusive=True)

    def _demo_loading_worker(self) -> None:
        for page in range(1, 5):
            sleep(0.45)
            self.call_from_thread(
                self._update_loading_progress,
                page,
                50,
                page * 35,
            )
        total = 12
        self.call_from_thread(
            self._set_loading,
            "Loading pages for DEMO...",
            total,
            0,
        )
        for loaded in range(1, total + 1):
            sleep(0.2)
            self.call_from_thread(
                self._set_loading,
                f"Loading pages for DEMO... {loaded} loaded",
                total,
                loaded,
            )
        sleep(0.25)
        self.call_from_thread(self._set_ready)


if __name__ == "__main__":
    LoadingScreenReferenceApp().run()
