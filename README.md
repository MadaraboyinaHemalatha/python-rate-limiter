# Python Sliding Window Rate Limiter

## Description

A Python sliding-window rate limiter that controls API requests per user.

## Features

- Maximum 5 requests per user.
- 60-second sliding window.
- Uses collections.deque.
- Removes expired timestamps.
- Supports multiple users.
- O(1) amortised request processing.

## Data Structure

Dictionary of user IDs mapped to individual deques of timestamps.

## Technologies

Python, Collections, Deque.
