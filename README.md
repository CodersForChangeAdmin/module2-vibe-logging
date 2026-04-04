# Logic Error Exercise: ATM Balance Tracker

This exercise is about learning how to add logging to a program so that we can have an x-ray look inside it and see, what it is doing in real-time.

It contains a **logic error**:
- The program runs.
- It does **not** crash.
- But the result is wrong.

## Files

- `atm_tracker.py` - the buggy program you will debug.

## How to run

1. Open a terminal in this folder.
2. Run:

```bash
python task_manager.py
```

If that fails, try using `python3` instead of `python`, run:

```bash
python3 task_manager.py
```

3. When asked, enter a deposit amount like `50`.
4. Notice the result can look wrong (example: `$100` + `$50` becomes `$10050`).

## Your debugging task

Give Cursor this prompt:

> Help me add logging to this program to see the what is going on when the program runs.

Wait for Cursor to add the logging, then run the program again.

This is how the output of the program will likely look like:
![Example of logging output](assets/logging.png)
Note that since we are talking to a non-deterministic AI, your terminal output may most likely look slightly different!

Select the output in the terminal including the log messages and add it to the Cursor chat.
Then ask Cursor to break down the reason for the logic error using the log messages.

> Now that we have logging, help me understand the reason for the logic error in the program. Break it down using simple terms.

After Cursor explained you, why the logic error exists, you can ask it to fix it and run & test the program again.

## Why there is no "Red Wall" (stacktrace)

A stacktrace usually appears when Python hits a **runtime error** (something it cannot do).

In this program, Python is allowed to add strings together. For Python, `"100" + "50"` is valid and means "join these texts."

So:
- No crash
- No stacktrace
- Just a wrong result (logic error)

That is why logging is very useful here.