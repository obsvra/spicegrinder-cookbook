# Choosing Java and the jar

Running a SpiceGrinder tool from its jar (`java -cp <jar> com.obsvra.spicegrinder.tools.<Tool> ...`) needs two choices: which `java`, and which jar. The installed launchers (`grind`, `validate`, `analyze` and the rest) make both for you; this page is for running the jar directly, for example with your own classes on the classpath.

## Which Java

SpiceGrinder targets JDK 25 (`maven.compiler.release` in `pom.xml`). An older `java` fails with `UnsupportedClassVersionError` on the jar's class files, which says nothing about the model or component you are running.

1. **Prefer a packaged install's bundled runtime.** It is always the right version, with nothing to detect. On macOS it is `/Applications/SpiceGrinder Pro.app/Contents/Resources/cli/Contents/runtime/Contents/Home/bin/java` inside the installed desktop app (or `SpiceGrinder Free.app`), `SpiceGrinder-Pro.app/Contents/runtime/Contents/Home/bin/java` in the command-line package wherever it was unzipped, or `dist-platform/jpackage-*/SpiceGrinder-*.app/Contents/runtime/Contents/Home/bin/java` in a local build. Windows and Linux installs follow the same jpackage layout under a different root: search for it rather than assume a path.
2. **Otherwise, check the system `java`** with `java -version`. If it is older than 25, look for a newer JDK (macOS: `/usr/libexec/java_home -V`, or a path such as Homebrew's `/opt/homebrew/opt/openjdk@25/bin/java`) before concluding that anything else is wrong.

The bundled runtime's `java` takes any `-cp`, so it also works when you need your own compiled classes beside SpiceGrinder's. The launchers themselves don't: their classpath is fixed to the SpiceGrinder jar (see the `.cfg` files under `Contents/app/` in the app bundle).

## Which jar

A packaged app's bundled jar (`Contents/app/spicegrinder-*.jar`) is a snapshot of the release it came from. In a SpiceGrinder repository checkout, `target/spicegrinder-*.jar` can be newer, and running the older one can bring back a bug that has since been fixed.

- If both exist, compare their modification times and use the newer one. In `target/`, prefer the `-pro.jar` when there is one, else the plain jar.
- If there is only a packaged app, its jar is the one to use. That is the usual case for anyone using SpiceGrinder rather than working on it.
