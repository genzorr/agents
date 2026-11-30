# Check a Docker image rebuild

Use this page when editing a Dockerfile or investigating slow rebuilds. Start with the project's supported build context, target stage, dependency manifests and runtime smoke command. Keep the builder, platform, build arguments and context path the same when comparing two builds.

## Preserve useful cache

Copy every file needed by the dependency install before copying frequently changed application code. This can include lockfiles, workspace manifests, local packages and install scripts. Changing one of those inputs should invalidate the dependency step. A source-only edit should reuse that step when the install does not depend on the edited files.

Keep `.dockerignore` aligned with what the build really reads. Exclude credentials, local environments, generated output and repository metadata unless a specific build input is intended. Use BuildKit secret or SSH mounts for private build inputs. Keep package-manager cache mounts separate from the files the running image needs. Retain the existing builder and cache while iterating. Use the project's cache export configuration when its CI builders do not share local state.

Use a separate build stage if compilers, development dependencies or generated intermediates do not belong in the final image. Copy the runtime outputs and verify the deployed command, user and libraries. Install OS packages and clean their package indexes in the same layer when the base requires that step. Keep one logical operation per line and avoid splitting a package-manager transaction across dependent layers.

## Prove source-only and dependency rebuilds

This small Linux example uses Docker Buildx with a single-platform builder that can load its result into the local image store and already has access to `ubuntu:22.04`. It uses no package network during the build. Run it from a new empty directory as a shell block. It creates a local image tag and leaves its build cache available. The dependency step copies a version marker to stand in for an install.

```sh
set -eu
run_id=$(od -An -N 8 -tx1 /dev/urandom | tr -d ' \n')
test "${#run_id}" -eq 16
tag="docker-rebuild-demo:$run_id"

cat > Dockerfile <<'DOCKERFILE'
FROM ubuntu:22.04
WORKDIR /srv
COPY dependency-version.txt ./
RUN install -D -m 0644 dependency-version.txt /runtime/installed-version
COPY . .
CMD ["sh", "/srv/app.sh"]
DOCKERFILE

printf '%s\n' .git .venv > .dockerignore
mkdir .git .venv
printf '%s\n' 'synthetic context sentinel' > .git/sentinel
printf '%s\n' 'synthetic context sentinel' > .venv/sentinel
write_dependency() {
    printf '%s\n%s\n' "$1" "$tag" > dependency-version.txt
}

write_app() {
    printf '%s\n' 'test ! -e /srv/.git && test ! -e /srv/.venv || exit 1' > app.sh
    printf 'printf "app-%s dep=%%s\\n" "$(head -n 1 /runtime/installed-version)"\n' "$1" >> app.sh
}

build() {
    docker buildx build --load --pull=false --network=none --progress=plain -t "$tag" .
}

write_dependency 1
write_app v1
build
write_app v2
build
write_dependency 2
build
docker run --rm --pull=never --network=none "$tag"
printf 'Local image: %s\n' "$tag"
```

Compare the plain output for the `RUN install` step. The source-only edit should show `CACHED`. Changing the dependency marker should run the install again. The tag in the marker makes this run's inputs distinct from earlier examples. The final run should print `app-v2 dep=2` and exit zero, which also checks that both sentinel directories were excluded.

For a project image, use the real install command, lockfile and runnable smoke check. Record which step reused cache, which reran and whether the final image behaved as intended. A cached step alone establishes cache reuse. The marker example does not exercise a package registry, a production service or a deployment. If Docker or the selected builder is unavailable, record the inspection and the missing build/run evidence.

[Docker cache guide](https://docs.docker.com/build/cache/optimize/) · [Build secrets](https://docs.docker.com/build/building/secrets/)
