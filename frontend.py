from nicegui import ui
import base64

def init_ui():
    with ui.column().classes('w-full items-center gap-4 p-4'):
        ui.label('Local AI Alt Text Generator').classes('text-2xl font-bold')
        
        # Image preview state
        img_preview = ui.image().classes('w-96 rounded-lg shadow-md hidden')
        
        # Caption state
        caption = ui.textarea(label='Generated Caption').classes('w-96').props('readonly')
        
        async def handle_upload(e):
            # Read the file content
            data = e.content.read()
            # Convert to base64 for preview
            b64_img = base64.b64encode(data).decode('utf-8')
            img_preview.source = f'data:{e.type};base64,{b64_img}'
            img_preview.classes(remove='hidden')
            
            # Clear previous caption
            caption.value = ''
            
            ui.notify('Image uploaded successfully!')

        ui.upload(on_upload=handle_upload, auto_upload=True, label='Upload Image').classes('w-96')
        
        img_preview
        
        async def generate_caption():
            if not img_preview.source:
                ui.notify('Please upload an image first', type='warning')
                return
            
            # Mock backend call
            ui.notify('Generating caption...')
            # Simulate delay or processing
            import asyncio
            await asyncio.sleep(1)
            
            # Placeholder result
            caption.value = "A placeholder alt text for the uploaded image. This describes the visual content."
            ui.notify('Caption generated!')

        ui.button('Generate Caption', on_click=generate_caption).classes('w-96')
        
        caption
        
        def copy_to_clipboard():
            if not caption.value:
                ui.notify('No caption to copy', type='warning')
                return
            ui.clipboard.write(caption.value)
            ui.notify('Copied to clipboard!')

        ui.button('Copy to Clipboard', on_click=copy_to_clipboard).classes('w-96')

if __name__ in {"__main__", "__mp_main__"}:
    init_ui()
    ui.run(title='Local AI Alt Text')
