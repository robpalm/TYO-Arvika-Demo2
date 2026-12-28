; TYO-Arvika 1988-2026 / v0.8
; Entry must remain first in CODE. CPU-only sections may load into Fast RAM.
; All DMA sources must remain in DATA_C or AllocMem(MEMF_CHIP) buffers.
        include "src/hardware.i"
        code
        include "src/demo.s"
        include "src/system.s"
        include "src/memory.s"
        include "src/graphics.s"
        include "src/copper.s"
        include "src/scrolltext.s"
        include "src/music.s"

        data
movement_direction: dc.w 1
        include "src/copper-data.s"
        include "src/tables.s"
        ; Each of the 50 rows has 15 MOVEs, with a WAIT between rows.
        ifne logo_shading_end-logo_shading-((line_step_table_end-line_step_table)/2)*28
        fail "Logo shading must contain seven MOVE pairs per raster line"
        endc
        ifgt copper_template_end-copper_template-4+8+((line_step_table_end-line_step_table)/2)*64-4+8+copper_scroll_section_end-copper_scroll_section-COPPER_SIZE
        fail "Director's Cut Copper list exceeds its Chip RAM allocation"
        endc
        include "src/character-widths.s"
        include "src/music-state.s"
        include "src/music-song.s"
        include "src/music-assets.s"
        even
        include "src/tail.s"

        data_c
        include "src/graphics-assets.s"
        include "src/music-samples.s"

        bss
        include "src/variables.s"
        include "src/music-bss.s"
        end
