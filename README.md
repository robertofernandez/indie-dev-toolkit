# IndieDevToolkit

**Built by game developers, for game developers.**

IndieDevToolkit is a growing collection of free, open-source utilities designed to simplify everyday game development tasks, asset preparation, platform publishing, and workflow automation.

Born from real-world indie game development needs, this project aims to turn repetitive and time-consuming tasks into simple, reusable tools that anyone can use.

Whether you are preparing Steam achievements, processing game assets, managing localization files, or automating your development workflow, IndieDevToolkit helps you spend less time on repetitive tasks and more time making games.

Free. Open source. Engine agnostic. Community driven.

## Philosophy

- Free and open source.
- Game engine agnostic.
- Platform independent whenever possible.
- Simple, practical, and reusable tools.
- Non-destructive asset processing.
- Reproducible and configurable results.
- Batch processing and automation friendly.
- No unnecessary dependencies.
- Suitable for both independent developers and professional studios.

Each utility should solve a specific problem without requiring developers to adopt an entire framework or change their existing workflows.

## Tools

### Image and asset processing

ImageToolkit provides standalone utilities for preparing game images and graphical assets.

| Tool | Description | Status |
|---|---|---|
| [Grayscale Generator](tools/image-toolkit/README.md) | Batch PNG grayscale conversion with tonal adjustments and alpha preservation for locked achievements and disabled UI assets. | Available |

More utilities will be added as the project evolves.

## Roadmap

The following areas represent potential future additions rather than committed features or release dates.

### Image processing

- Batch image resizing.
- Image format conversion.
- Grayscale and disabled asset generation.
- Brightness, contrast, gamma, and saturation adjustments.
- Transparent padding normalization.
- Automatic transparent border trimming.
- Sprite sheet and texture atlas generation.
- Image optimization and compression.
- UI state asset generation.

### Platform publishing

- Steam achievement asset generation.
- Steam store capsule preparation.
- Platform-specific image resizing and validation.
- Store screenshot preparation.
- Promotional asset generation.
- Publishing asset validation.

### Audio processing

- Batch audio format conversion.
- Volume normalization.
- Audio compression and optimization.
- Silence trimming.
- Audio asset validation.

### Localization

- Translation file validation.
- Missing translation detection.
- Character encoding validation.
- Localization format conversion.
- Duplicate and unused localization key detection.

### General game development

- Asset naming validation.
- Duplicate asset detection.
- Asset inventory generation.
- Build and release utilities.
- Development workflow automation.
- Project maintenance utilities.

## Getting started

GameDev Forge is currently in its early stages of development.

The initial utilities will be implemented in Python, with a focus on straightforward installation, command-line usage, and cross-platform compatibility.

Individual tools will include their own documentation, requirements, usage examples, and configuration options.

## Design principles

### Non-destructive processing

Tools should preserve original assets by default. Generated files should be written to separate destinations unless the user explicitly requests otherwise.

### Automation first

Utilities should support command-line execution and batch processing whenever applicable, making them suitable for integration into development pipelines, build systems, and automated workflows.

### Engine independence

GameDev Forge is not tied to a specific game engine.

The tools are intended to be useful for developers working with Unity, Unreal Engine, Godot, custom engines, and other game development environments.

### Quality over complexity

Tools should prioritize reliable results, predictable behavior, clear documentation, and ease of use over unnecessary architectural complexity.

### Transparency

Processing algorithms, configuration options, dependencies, and known limitations should be documented.

## Documentation

Documentation will be provided for each available utility, including:

- Installation instructions.
- Usage examples.
- Configuration options.
- Supported input and output formats.
- Processing algorithms.
- Known limitations.

## Contributing

Contributions are welcome.

You can help improve GameDev Forge by:

- Reporting bugs.
- Suggesting new utilities.
- Improving existing tools.
- Contributing new implementations.
- Adding automated tests.
- Improving documentation.
- Sharing real-world game development use cases.

For substantial changes or new utilities, please open an issue first to discuss the proposed implementation.

## Project status

GameDev Forge is an evolving project built around practical game development needs.

New tools will be introduced incrementally as new problems and opportunities arise.

There is no fixed release schedule.

## Disclaimer

GameDev Forge is an independent open-source project.

It is not affiliated with, endorsed by, or sponsored by Valve Corporation, Steam, Unity Technologies, Epic Games, or any other game engine or distribution platform provider.

Platform-specific utilities are intended to help developers prepare their own assets and should not be considered official platform tools.

## License

This project is licensed under the MIT License.

---

**Less repetitive work. More game development.**
