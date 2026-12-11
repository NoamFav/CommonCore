/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strdup(const char *src) {
  size_t len;
  char *cp;

  if (!src)
    return (NULL);
  len = nf_strlen(src);
  cp = malloc((len + 1) * sizeof(char));
  if (!cp)
    return (NULL);
  nf_memcpy(cp, src, len + 1);
  return (cp);
}
