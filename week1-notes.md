# Week 1 Notes

## Definitions (from memory)
- Variable: a named label for a value, and the value can be any type and can change
- List: ordered sequence of items accessed by position, written with [ ]
- Dictionary: collection of key-value pairs accessed by a unique key, written with { }
- Function: reusable block of code, defined with def, called by name, can return a result
- Parameter: placeholder variable in a function's parentheses (the value passed in is the argument)
- API: set of rules that let two pieces of software talk to each other
- JSON: text-based format for storing data as key-value pairs, readable by most languages
- Virtual environment: a separate toolbox of packages and versions for one project only
- Commit: a snapshot of my project saved to my LOCAL history, with a message
- Push: uploading my local commits to the remote (GitHub)

## Corrections
- Commit is local. Push is what sends it to GitHub. The -m flag just adds the message.
- json.dump writes data into a FILE. json.load reads a file into a variable.
- origin is the nickname for the remote URL, not the local copy.
- raise_for_status() turns a bad status code (404, 500) into an exception that except can catch.
- None means "no value at all", which is different from an empty string or empty list.
- Parameter is the placeholder in the definition. Argument is the value I pass in.
- .json() belongs to a response object, not a string.

## Reflection
The hardest thing this week was WEEK 1 itself, and what helped was patience.
Something I'm proud of: I found and fixed my own bugs by reading the error from the bottom up.

## Rules I've learned
- Public repo means public secrets. Keys never go in Git.
- Read errors from the bottom line first.
- 404 means the server replied and the request was bad. "getaddrinfo failed" means it never reached the server.
- Check input before using it: isdigit(), then the range, then try/except.
- Commit small and often. Push to back it up.