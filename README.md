# Support Ticket Summary

A beginner Python project that reads a file of customer support tickets and summarizes them by status, category, and resolution time.

## Why I'm building this

I have worked in customer support and call centre roles, where I handled customer requests and kept records of enquiries and follow-ups. I'm using Python to automate the kind of ticket summaries that are usually put together by hand.

## What it does

- Reads a CSV file of sample support tickets (made-up data only, no real customer information)
- Counts tickets by status and by category
- Calculates the average resolution time for resolved tickets (open tickets are left out)

## How to run it

1. Make sure Python 3 is installed
2. Download this repository
3. Run this command in the project folder:

```
python3 summary.py
```

## Sample output

```
Support ticket summary
----------------------
Tickets by status:
  Resolved: 11
  Open: 4
Tickets by category:
  Billing: 4
  Delivery: 5
  Product Question: 3
  Refund: 3
Average resolution time: 16.7 hours
```

## What I learned

- How to count items with a dictionary
- How to skip empty values so open tickets don't distort the average
- How to calculate an average from a total and a count

## Next steps

- Show the number of open tickets in each category
- Save the summary to a new file
