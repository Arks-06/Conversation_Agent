import reflex as rx

class AudioState(rx.State):
    bot_status: str = "Ready"
    is_recording: bool = False
    
    def start_recording(self):
        self.is_recording = True
        self.bot_status = "Listening..."
        return rx.call_script("window.startRecording()")
    
    def stop_recording(self):
        self.is_recording = False
        self.bot_status = "Processing..."
        return rx.call_script("window.stopRecording()")
    
    def reset_status(self):
        self.bot_status = "Ready"

def index() -> rx.Component:
    return rx.fragment(
        rx.script(src="/audio.js"),
        rx.center(
            rx.vstack(
                rx.heading("Voice Assistant", size="8", weight="bold"),
                
                rx.badge(
                    AudioState.bot_status, 
                    color_scheme=rx.cond(AudioState.is_recording, "red", "blue"),
                    size="3",
                    variant="soft"
                ),
                
                rx.button(
                    rx.icon(tag=rx.cond(AudioState.is_recording, "square", "mic")),
                    rx.cond(AudioState.is_recording, "Stop Recording", "Push to Talk"),
                    on_click=rx.cond(
                        AudioState.is_recording, 
                        AudioState.stop_recording, 
                        AudioState.start_recording
                    ),
                    size="4",
                    color_scheme=rx.cond(AudioState.is_recording, "red", "cyan"),
                    radius="full",
                    padding="2em",
                ),
                
                rx.button(
                    "Hidden Reset",
                    id="reset-status-btn",
                    on_click=AudioState.reset_status,
                    display="none"
                ),
                
                spacing="6",
                align_items="center",
                text_align="center",
            ),
            height="100vh",
            width="100vw",
        )
    )

app = rx.App()
app.add_page(index, title="Audio Bot")