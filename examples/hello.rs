use std::env;

fn main() {
    let name = env::args().nth(1).unwrap_or_else(|| String::from("World"));
    let greetings = [
        ("English", format!("Hello, {}!", name)),
        ("中文", format!("你好，{}！", name)),
        ("日本語", format!("こんにちは、{}！", name)),
    ];

    println!("🦀 Rust says:");
    for (lang, text) in greetings {
        println!("  [{:<7}] {}", lang, text);
    }
}
