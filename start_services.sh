#!/bin/sh

nginx

python main.py &

python bot.py &

tail -f /dev/null