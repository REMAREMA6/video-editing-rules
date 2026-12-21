# The process

As it ran for the first video (2026-12-18 to 2026-12-21). Each box is explained in `process-explained.md`.

```mermaid
flowchart TD
    A[Reference video] --> B[Study: picture + sound]
    B --> C[Context: song + clips]
    C --> D{Owner picks message}
    D --> E[Story rules]
    E --> F[Clips needed]
    F --> G[Owner downloads clips]
    G --> H[Store in Sanity]
    H --> I{Clips fit?}
    I -- no --> F
    I -- yes --> J[Build: cut to sound hits]
    J --> K[Draft video]
    K --> L{Same story?}
    L -- no --> J
    L -- yes --> M[Finished]
```

The last check ("Same story?") has not yet been done in full. The first draft was checked from still pictures only, and the owner judged it a success.
