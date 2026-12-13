#!/bin/sh
# Runs ./gradlew <args> in the current folder under the build lock; tries again (up to 6 times, 40 s apart)
# when Maven Central answered 429 (too many requests). Downloaded files stay in the Gradle cache between tries.
LOG=${GR_LOG:-/dev/stdout}
i=1
while [ $i -le 6 ]; do
  flock /home/user/ref/build.lock ./gradlew --console=plain "$@" > "$LOG.try" 2>&1; rc=$?
  cat "$LOG.try" >> "$LOG"
  if [ $rc -eq 0 ] || ! grep -q 'status code 429' "$LOG.try"; then rm -f "$LOG.try"; echo "exit $rc (try $i)" >> "$LOG"; exit $rc; fi
  echo "429 on try $i, waiting" >> "$LOG"; i=$((i+1)); sleep 40
done
exit 1
