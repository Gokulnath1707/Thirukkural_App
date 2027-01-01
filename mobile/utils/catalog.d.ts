export function escapeLike(value: unknown): string;
export function buildSearchQuery(
  rawQuery: string,
  filters?: { paalId?: number | string; iyalId?: number | string; adhikaramId?: number | string },
): { sql: string; params: Array<string | number> };
export function cleanKuralText(value: unknown): string;
