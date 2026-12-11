/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strrchr(const char *s, int c) {
  size_t i;

  i = nf_strlen(s);
  while (i != (size_t)-1 && s[i] != (char)c)
    i--;
  if (i == (size_t)-1)
    return (NULL);
  return ((char *)s + i);
}
