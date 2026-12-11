/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strnstr(const char *big, const char *little, size_t len) {
  size_t i;
  size_t l_len;

  if (!*little)
    return ((char *)big);
  l_len = nf_strlen(little);
  i = 0;
  while (big[i] && i + l_len <= len) {
    if (nf_strncmp(big + i, little, l_len) == 0)
      return ((char *)(big + i));
    i++;
  }
  return (NULL);
}
