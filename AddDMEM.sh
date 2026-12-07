#!/bin/bash
service=$(cat /sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/cgroup.subtree_control | sed 's/[^ ]* */+&/g')
appslice=$(cat /sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/cgroup.subtree_control | sed 's/[^ ]* */+&/g')
echo "$service +dmem" | tee "/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/cgroup.subtree_control" > /dev/null
echo "$appslice +dmem" | tee "/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/cgroup.subtree_control" > /dev/null

