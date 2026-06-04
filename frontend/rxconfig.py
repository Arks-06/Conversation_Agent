import reflex as rx

config = rx.Config(
    app_name="frontend",
    backend_port=8005,
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)