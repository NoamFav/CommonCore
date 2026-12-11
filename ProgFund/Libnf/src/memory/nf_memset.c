/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void *nf_memset(void *s, int c, size_t n) {
  size_t i;
  unsigned char *p;

  p = s;
  i = 0;
  while (i < n) {
    p[i] = (unsigned char)c;
    i++;
  }
  return (s);
}
