/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void *nf_memmove(void *dest, const void *src, size_t n) {
  unsigned char *d;
  const unsigned char *s;
  size_t i;

  s = src;
  d = dest;
  i = n;
  if (d > s)
    while (i-- > 0)
      d[i] = s[i];
  if (d < s)
    return (nf_memcpy(dest, src, n));
  return (dest);
}
