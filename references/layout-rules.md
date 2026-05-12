# Layout Rules

These rules exist to prevent text collisions and to keep subtitles readable.

## Default frame assumptions

- Default aspect ratio: `16:9`
- Think in normalized space so the rules scale with resolution
- If not told otherwise, reserve the bottom `16%` of the frame for captions

## Safe zones

- Outer safe margin: at least `7%` on left and right, `7%` on top
- Main content area ends above the caption lane
- Keep at least `3%` frame height between the bottom of the content area and the top of the caption lane

## Subtitle lane

- Subtitle lane belongs only to subtitles or tightly related speaker labels
- Do not place diagrams, logos, code blocks, or callouts inside it
- Captions should usually be `1-2` lines only
- If the caption would exceed `2` lines, rewrite or split the scene

## Text density

- Title: max `2` lines
- Supporting body copy: max `4` lines
- One frame should communicate one main point
- When in doubt, split into more scenes instead of shrinking text

## Language-specific defaults

### English

- Prefer `<= 42` characters per subtitle line
- Split at phrase boundaries, not mid-thought
- Watch for long repo names and URLs; turn them into staged reveals if needed

### Chinese

- Prefer `<= 18` Han characters per subtitle line
- Increase line-height slightly compared with English
- Avoid mixing too many Latin tokens into one subtitle line; split if necessary

## Minimum spacing

- Keep at least `40px` equivalent spacing between title blocks and body blocks at `1920x1080`
- Keep at least `40px` equivalent spacing between body content and caption lane
- Keep logos and corner labels away from active text clusters

## Failure policy

If any frame still feels crowded after normal wrapping:

1. reduce copy
2. split the scene
3. simplify the visual

Do not solve crowding by only shrinking font size.
