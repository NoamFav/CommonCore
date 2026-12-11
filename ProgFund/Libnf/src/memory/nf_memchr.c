/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void *nf_memchr(const void *s, int c, size_t n) {
  const unsigned char *src;
  size_t i;

  src = s;
  i = (size_t)-1;
  while (++i < n)
    if (src[i] == (unsigned char)c)
      return ((void *)(src + i));
  return (NULL);
}
