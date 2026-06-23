from typing import List

from model.block import Block
from model.enums import PageType, AltroMode
from model.page import Page


class InvoiceSplitter:
    def __init__(self, altro_mode: AltroMode):
        self.altro_mode = altro_mode
        self.altro_collector = []  # for GROUP mode

    def split(self, pages: List[Page]) -> List[Block]:
        blocks = []
        current_block = None

        for page in pages:

            if page.type == PageType.FATTURA:
                # 
                if current_block is None or current_block.invoice_number != page.invoice_number:
                    current_block = Block(
                        block_type=PageType.FATTURA,
                        pages=[],
                        invoice_number=page.invoice_number
                    )
                    blocks.append(current_block)

                current_block.add_page(page.number)

            elif page.type == PageType.ALTRO:
                self._handle_altro(page, blocks)

            else:
                # unknown pages — your policy
                pass

        if self.altro_mode == AltroMode.GROUP:
            self._merge_altro_group(blocks)

        return blocks

    def _handle_altro(self, page: Page, blocks: List[Block]):
        if self.altro_mode == AltroMode.DISCARD:
            return

        if self.altro_mode == AltroMode.SPLIT:
            if blocks and blocks[-1].block_type == PageType.ALTRO:
                blocks[-1].add_page(page.number)
            else:
                blocks.append(Block(PageType.ALTRO, [page.number]))

        if self.altro_mode == AltroMode.GROUP:
            self.altro_collector.append(page.number)

    def _merge_altro_group(self, blocks: List[Block]):
        if not self.altro_collector:
            return
        blocks.append(Block(PageType.ALTRO, self.altro_collector))
