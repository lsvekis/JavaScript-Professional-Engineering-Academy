// class Notification(title)           format() -> "[info] <title>"
// class Warning extends Notification   format() -> "[warning] <title>"
// class Alert extends Warning(title, code) format() -> "[warning] <title> (code <code>)"
//   Alert must reuse Warning's format with super.format().
// Print the format() of: Notification("Saved"), Warning("Low disk"), Alert("Server down", 503)
