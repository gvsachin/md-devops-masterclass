#!/bin/bash

for i in git jenkins docker kubernetes terraform
do
	mkdir $i
	touch $i/Notes.md
done
