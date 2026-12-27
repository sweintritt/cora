# Changelog

## [Unreleased]

### Added

- Added `cora play --normalize` to reduce jumps in volume during playback.

### Fixed

- The order of keywords is no not relevant to find stations.

## [v0.12.0] - 2026-07-29

### Fixed

- Handling not existing IDs nicely.
- Import command now uses a given URL.
- Loading all stations again.

### Changed

- Loading not all stations at once to show progress while importing.

## [v0.11.0] - 2025-10-09

### Fixed

- Version command now shows current version.
- Using only one database connection.

## [v0.10.0] - 2025-08-29

### Changed

- Switched to python.
- Easier search for stations by providing keywords to the play command.

### Added

- Show id of the current station playing.

## [v0.9.2] - 2022-07-22

### Fixed

- Last played station is only saved the first time.
- Fixed error in cli parser.

## [v0.9.1] - 2022-07-12

### Fixed

- Unable to load stations. Error with the sent user agent. 

## [v0.9.0] - 2022-07-09

### Added

- Import from https://www.radio-browser.info/, because RadioSure no longer works.
- 'play last' command.
- Settings to store last played station, date of the last update and the version used to create the database.
- Unittests

### Fixed

- The find command did ignore the country value.

## [v0.8.0] - 2022-04-16

### Added

- Added find commmand. To search for stations by name, genre and country.

### Changed

- Removed language from the list output

## [v0.7.0] - 2021-07-31

### Added

- Help command.
- Showing the currently playing song.
- Play a random station.
- Info and List command now show addedBy.
- Help is showing the default value for the file option.

### Changed

- Switch to gstreamer.
- Removed 'now playing', because it looks strange in a long list of songs.
- The description in the info output is now wrapped.
- Transaction for radio sure import.

### Fixed

- The radio-sure import now removes all entries added by itself before import new data.
- Exit playing with any key did not work because play in the gstreamer implementation blocks.

## [v0.6.0] - 2021-04-10

### Added

- Info command.
- Version command.
- Help command.

### Removed

- Debug option for commands.
- find command.
- stop command.
- interactive mode.

### Fixed

- Deserialization of urls.

## [v0.5.0] - 2021-02-26

### Added

- debug flag for logging configuration.
- Added Cli parser and help option.
- Search command.
- Show usage of commands.

## [v0.3.0] - 2020-12-17

### Added

- In-Memory database.
- Demo stations.
- Simple Command-line

### Fixed

- Segmentation Fault on exit.

## [v0.2.0] - 2020-02-12

### Changed

- CMake build.
- Switched to QtMediaPlayer.

## [v0.1] - 2020-01-31

### Added

- Initial version.
