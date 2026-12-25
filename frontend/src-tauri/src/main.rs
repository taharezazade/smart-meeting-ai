use tauri::{Manager, RunEvent};
use tauri_plugin_shell::ShellExt;

fn main() {
    tauri::Builder::default()
        .plugin(tauri_plugin_shell::init())
        .setup(|app| {
            let data_dir = app.path().app_data_dir()?;
            std::fs::create_dir_all(&data_dir)?;
            let data_path = data_dir.to_string_lossy().to_string();
            let sidecar = app.shell().sidecar("smart-meeting-backend")?;
            let (_receiver, child) = sidecar
                .env("STORAGE_PATH", data_path)
                .env("HOST", "127.0.0.1")
                .env("PORT", "8000")
                .env("LOG_FILE", data_dir.join("logs/app.log").to_string_lossy().to_string())
                .env("WHISPER_MODEL", "small")
                .env("WHISPER_DEVICE", "cpu")
                .env("WHISPER_COMPUTE_TYPE", "int8")
                .spawn()?;
            app.manage(std::sync::Mutex::new(child));
            Ok(())
        })
        .build(tauri::generate_context!())
        .expect("Smart Meeting AI desktop runtime failed")
        .run(|app, event| {
            if let RunEvent::Exit = event {
                if let Some(child) = app.try_state::<std::sync::Mutex<tauri_plugin_shell::process::CommandChild>>() {
                    if let Ok(mut child) = child.lock() {
                        let _ = child.kill();
                    }
                }
            }
        });
}
