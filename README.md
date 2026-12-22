# learnig Stage 1 of Data Engineering 

## linux is first base step for statring 
 Ubuntu – One of the most beginner-friendly distros, widely used for personal and server use. It has great community support.

    CentOS (discontinued, replaced by AlmaLinux/Rocky Linux) – Previously a popular choice for servers, based on Red Hat Enterprise Linux (RHEL).

    Debian – A very stable and reliable distro, often used as a base for other distros like Ubuntu.

    Fedora – A cutting-edge distro that introduces new features before they reach RHEL.

    Arch Linux – A lightweight, rolling-release distro for advanced users who like customization.

    Kali Linux – Designed for cybersecurity and penetration testing.

    Alpine Linux – A lightweight, security-focused distro often used in containe

# learning on day 4 with file system and memory processing and program management 


MODULE 1 - DAY 2 REVISION

Program: A set of instructions.
Process: A running instance of a program.
File system: A mechanism for organizing and managing stored files.
Metadata: Information describing other data.
Root directory: The topmost directory of a file system hierarchy.
File extension: A naming convention indicating an intended format, not a conversion mechanism.


# Day 2 learning roadmap
## Lesson	Topic
2.1	File system fundamentals
2.2	Files, directories and root directory
2.3	Absolute and relative paths
2.4	Current working directory
2.5	Environment variables
2.6	PATH and executable discovery
2.7	Practical troubleshooting
2.8	Assessment

## Remember: A file system is one of the mechanisms through which an operating system manages persistent data.
## Lifelong engineering principle: Preserve your source data so that you can reproduce your results.

# Day 4 Learning of Pathlib and os modules 

PATHLIB REVISION NOTES

Path: Object representing a file system path.
PurePosixPath: Linux-style path manipulation without filesystem access.
.parent: Immediate parent path.
.parents[n]: Zero-based ancestor indexing.
.resolve(): Resolved absolute path.
__file__: Script file path when available.
Path.cwd(): Current working directory.
/ operator: Joins path components.


## Q1. Absolute path vs relative path
### Original score: 1.5/2

Your answer: Absolute path is a complete address of a file or directory, while relative path is connected with the current directory, moving inside from the current directory.

Interview-ready answer: An absolute path specifies the complete location of a file or directory starting from the root, whereas a relative path specifies its location with respect to a starting directory, typically the current working directory.

## Q2. Current working directory vs script location
### Original score: 1.5/2

Your definition of the current working directory was correct. However, the script location is not necessarily the directory from which we execute the script.

### Remember for life: Where a program is stored and where a program is executed from are two different concepts.

## Q3. Scheduler troubleshooting
### Original score: 1.5/2

You correctly identified that an incorrect path could cause the failure. You also suggested using pathlib.

However, using pathlib alone does not guarantee that your program will work from every directory.

Also investigate whether the scheduler is running under a different user account with different permissions.
Now the file location is constructed using the script's location instead of the current working directory.

Engineering principle: Identify the root cause before implementing the solution.


# Day 4 — Practical 2 Assessment & Feedback
Mani, your understanding of pathlib has improved considerably. You have correctly completed all five output predictions and marked all nine practical tasks as completed.

There are two minor technical corrections we need to address before proceeding.

## Q1. String vs Path object — 2/2
Your understanding is correct.

A string represents textual data, whereas a Path object represents a file system path and provides specialized functionality for manipulating it.
## Remember: A Path object is not simply a string containing an address. It is an object with specialized properties and methods for working with paths.

## Q2. Does creating a Path object create a file? — 2/2
Correct.

The Path() constructor represents a location. The .touch() method creates an empty file if it does not exist, assuming the parent directory exists and permissions allow it.

## Q3. Why use Path(__file__).resolve() in ETL pipelines? — 1.5/2
Your understanding is mostly correct.

However, you mentioned accessing files from the current working directory.

## The main purpose of this technique is to construct paths independently of the current working directory.
