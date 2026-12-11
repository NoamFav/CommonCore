/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void *nf_memcpy(void *dst, const void *src, size_t n) {
  size_t i;
  unsigned char *d;
  const unsigned char *s;

  i = 0;
  d = dst;
  s = src;
  while (i < n) {
    d[i] = s[i];
    i++;
  }
  return (dst);
}
