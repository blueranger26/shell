#!/bin/bash

echo "Enter a string:"
read str

cleaned=$(echo "$str" | tr -d ' ' | tr 'A-Z' 'a-z')
reversed=$(echo "$cleaned" | rev)

if [ "$cleaned" = "$reversed" ]; then
    echo "Palindrome"
else
    echo "Not a Palindrome"
fi
