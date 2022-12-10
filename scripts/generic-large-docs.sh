#!/bin/bash
# @deprecates: CheckLargeDocs
# @group: Generic
# @url: https://docs.fedoraproject.org/en-US/packaging-guidelines/#_documentation
# @text: Large documentation must go in a -doc subpackage. Large could be size
# @text: (~1MB) or number of files.

min=10000
max=1000000
docdir='./usr/share/doc'

if unpack_rpms; then
    size=$(for rpm in rpms-unpacked/*; do
               [[ $rpm = *-doc-* ]] && continue
               [[ $rpm = *-javadoc-* ]] && continue
               (cd $rpm; test -d $docdir \
                && (find $docdir -exec du -sb '{}' + |cut -f1))
           done | paste -sd+ |bc)
    # In case there is no documentation at all
    size=${size:=0}

    count=$(for rpm in rpms-unpacked/*; do
               [[ $rpm = *-doc-* ]] && continue
               [[ $rpm = *-javadoc-* ]] && continue
               (cd $rpm; test -d $docdir && find $docdir -type f)
            done | wc -l)

    echo "Documentation size is $size bytes in $count files."
    test $size -lt $min && exit $FR_PASS
    test $size -gt $max && exit $FR_FAIL
fi
exit $FR_PENDING
