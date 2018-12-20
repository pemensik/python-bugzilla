#!/bin/bash
# @group: Python
# @url: https://docs.fedoraproject.org/en-US/packaging-guidelines/Python_Eggs/
# @text: Binary eggs must be removed in %prep

cd BUILD/* &>/dev/null || {
    echo "Cannot find any build in BUILD directory (--prebuilt option?)"
    exit $FR_PENDING
}
eggs=$( find . -name \*.egg)
if [ -n "$eggs" ]; then
    echo "Binary egg files not removed in %prep: $eggs"
    exit $FR_FAIL
else
    exit $FR_PASS
fi
