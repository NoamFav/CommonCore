/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_lstadd_back(t_list **lst, t_list *new) {
  if (!*lst)
    *lst = new;
  else
    nf_lstlast(*lst)->next = new;
}
