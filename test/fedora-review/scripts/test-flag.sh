#!/bin/bash
# @group: Generic
# @type: MUST
# @url:http://flags.com
# @text: Flags should work OK
# !!register flag <name>  <doc>
# @register-flag: EPEL6  Enable EPEL6 checking
# @register-flag: EPEL7  Enable EPEL7 checking
# @set-flag: EPEL7 7
if [ -n  "${FR_FLAGS[EPEL7]}" ]; then
    echo "flags:  ${FR_FLAGS['EPEL7']}  ${FR_FLAGS['EPEL6']}"
    exit $FR_PASS
else
    echo EPEL7 flag is not set
    exit $FR_FAIL
fi

