# Content Sentinel

A command-line Python application that acts as a vigilant 'content sentinel' for your local file system. Users configure watch paths (directories or specific text files) and a list of keywords or regular expressions within a simple configuration file. The bot continuously monitors these paths. For directories, it watches for new files to appear that contain any of the specified keywords/patterns in their content. For specific text files (e.g., log files), it monitors for new lines appended to the file that contain the keywords/patterns. Upon detection, 'Content Sentinel' triggers a real-time notification (e.g., console output, or logging to a dedicated events file) detailing the file path, the matched keyword/pattern, and the timestamp. This is useful for developers monitoring build logs for errors, system administrators tracking specific events in application logs, or anyone needing to be alerted when certain critical information becomes available in constantly updated or newly created text-based files without needing to constantly manually check.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd content-sentinel
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start Content Sentinel.

## Project Structure

```
├── main.py
├── config.py
├── sentinel.py
├── watchers.py
├── notifier.py
├── utils.py
├── integrations.py
├── event_storage.py
├── reporting.py
├── cli_commands.py
├── requirements.txt
└── README.md
```

## Modules

- **cli**: Core module for cli functionality.
- **core**: Core module for core functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
